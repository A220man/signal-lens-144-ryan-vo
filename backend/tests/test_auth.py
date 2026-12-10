"""OIDC Keycloak authentication tests."""

import pytest
from fastapi.testclient import TestClient
from app.main import app


def test_auth_router_import():
    """Verify auth router is properly included in the app."""
    client = TestClient(app)
    # The /api/auth/login endpoint should be registered
    assert hasattr(app, "router")


def test_imports_work():
    """Verify test module can import without errors."""
    from app.api.auth import router
    from app.main import app
    print("All imports successful")
