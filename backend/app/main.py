from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import init_db
from app.api import health, workflows, hooks, auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router, prefix="/api")
    app.include_router(workflows.router, prefix="/api")
    app.include_router(hooks.router, prefix="/api")
    app.include_router(auth.router, prefix="/api")

    # Store Keycloak config in app state for auth router access
    app.state.keycloak_url = settings.KEYCLOAK_URL or "http://localhost:8080"
    app.state.keycloak_realm = settings.KEYCLOAK_REALM or "signal-lens"
    app.state.keycloak_client_id = settings.KEYCLOAK_CLIENT_ID or "signal-lens-client"
    app.state.keycloak_client_secret = settings.KEYCLOAK_CLIENT_SECRET or ""

    return app


app = create_app()
