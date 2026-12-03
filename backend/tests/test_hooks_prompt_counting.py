import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_total_prompts_counts_distinct_prompt_ids():
    """Multiple events for one prompt count as one prompt, not many."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/hooks/ingest",
            json=[
                {"prompt_id": "p1", "session_type": "main", "event_type": "open"},
                {"prompt_id": "p1", "session_type": "main", "event_type": "router"},
                {"prompt_id": "p1", "session_type": "main", "event_type": "playbook"},
                {"prompt_id": "p2", "session_type": "main", "event_type": "principle"},
            ],
        )
        assert response.status_code == 202

        metrics = await client.get("/api/hooks/effectiveness")
        assert metrics.status_code == 200
        main = next(m for m in metrics.json() if m["session_type"] == "main")
        assert main["total_prompts"] == 2
        assert main["open_count"] == 1
        assert main["opens_per_100"] == 50.0
        assert main["router_count"] == 1
        assert main["playbook_count"] == 1
        assert main["principle_count"] == 1


@pytest.mark.asyncio
async def test_compare_endpoint_returns_deltas():
    """POST /api/hooks/compare returns non-zero deltas between snapshots."""
    before = [{
        "session_type": "main", "total_prompts": 4, "open_count": 1,
        "opens_per_100": 25.0, "router_count": 1, "playbook_count": 0,
        "principle_count": 0,
    }]
    after = [{
        "session_type": "main", "total_prompts": 4, "open_count": 3,
        "opens_per_100": 75.0, "router_count": 1, "playbook_count": 0,
        "principle_count": 0,
    }]
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post("/api/hooks/compare", json={"before": before, "after": after})
        assert response.status_code == 200
        assert response.json() == {"main": {"open_count": 2, "opens_per_100": 50.0}}
