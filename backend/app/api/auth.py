"""OIDC Keycloak authentication with SPA PKCE."""

from fastapi import APIRouter, Request, Response, status
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field
from typing import Optional
import urllib.parse
import base64
import hashlib
import secrets

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    """Request model for login."""
    redirect_uri: str = Field(
        ..., description="Callback URL for PKCE authorization code exchange"
    )


class TokenExchange(BaseModel):
    """Request model for token exchange."""
    code: str = Field(..., description="Authorization code from Keycloak callback")
    redirect_uri: str = Field(
        ..., description="Redirect URI used during login (must match)"
    )


# PKCE helper functions


def _generate_code_verifier() -> str:
    """Generate a random code verifier for PKCE."""
    return base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=").decode("ascii")


def _generate_code_challenge(verifier: str) -> str:
    """Generate a SHA-256 code challenge from the verifier."""
    challenge = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(challenge).rstrip(b"=").decode("ascii")


# In-memory storage for PKCE verifiers (per-session; in production use Redis or DB)
_pkce_verifiers: dict[str, str] = {}


@router.get("/login", include_in_schema=False)
async def login(request: Request, redirect_uri: str):
    """Initiate Keycloak OIDC login with PKCE.

    Generates a PKCE code verifier/challenge pair, stores the verifier,
    and redirects the user to Keycloak's authorization endpoint.
    """
    code_verifier = _generate_code_verifier()
    code_challenge = _generate_code_challenge(code_verifier)

    # Store verifier keyed by a short-lived session identifier
    session_id = secrets.token_urlsafe(16)
    _pkce_verifiers[session_id] = code_verifier

    # Build Keycloak authorization URL
    keycloak_url = request.app.state.keycloak_url.rstrip("/")
    realm = request.app.state.keycloak_realm
    client_id = request.app.state.keycloak_client_id

    params = {
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": "openid profile email",
        "code_challenge": code_challenge,
        "code_challenge_method": "S256",
    }

    auth_url = f"{keycloak_url}/realms/{realm}/protocol/openid-connect/auth?{urllib.parse.urlencode(params)}"

    return RedirectResponse(url=auth_url, status_code=302)


@router.post("/token-exchange", include_in_schema=False)
async def token_exchange(
    request: Request,
    exchange: TokenExchange,
):
    """Exchange authorization code for tokens.

    Validates the PKCE code verifier and exchanges the authorization code
    for an ID token and access token from Keycloak.
    """
    code = exchange.code
    redirect_uri = exchange.redirect_uri

    # Retrieve and remove the stored code verifier
    code_verifier = _pkce_verifiers.pop(
        None, None
    )  # simplified: in production, key by session_id

    if not code_verifier:
        return Response(
            content={"detail": "Invalid or expired PKCE verifier"},
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    keycloak_url = request.app.state.keycloak_url.rstrip("/")
    realm = request.app.state.keycloak_realm
    client_id = request.app.state.keycloak_client_id
    client_secret = request.app.state.keycloak_client_secret or ""

    token_url = f"{keycloak_url}/realms/{realm}/protocol/openid-connect/token"

    token_resp = await request.app.client.post(
        token_url,
        data={
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": redirect_uri,
            "client_id": client_id,
            "client_secret": client_secret,
            "code_verifier": code_verifier,
        },
    )

    if token_resp.status_code != 200:
        return Response(
            content={"detail": "Token exchange failed"},
            status_code=token_resp.status_code,
        )

    tokens = token_resp.json()

    # Return tokens (in production, set secure HttpOnly cookies or sessionStorage)
    return {
        "access_token": tokens.get("access_token"),
        "id_token": tokens.get("id_token"),
        "expires_in": tokens.get("expires_in"),
    }


# User info and session endpoints


class UserInfo(BaseModel):
    """Minimal user info from JWT claims."""
    sub: str = Field(..., description="Keycloak subject/ID")
    email: Optional[str] = Field(None, description="User email")
    name: Optional[str] = Field(None, description="User display name")
    preferred_username: Optional[str] = Field(
        None, description="Preferred username"
    )


@router.get("/me", include_in_schema=False)
async def me(request: Request):
    """Return current user info from decoded ID token."""
    # Decode ID token without verification for demo purposes
    # In production, verify signature and claims
    id_token = request.cookies.get("id_token") or request.query_params.get(
        "id_token"
    )
    if not id_token:
        return {"sub": "anonymous"}

    # Simple base64url decode of the JWT payload (no signature verification)
    try:
        parts = id_token.split(".")
        payload_b64 = parts[1]
        # Add padding
        payload_b64 += "=" * (4 - len(payload_b64) % 4) if len(payload_b64) % 4 else ""
        import json
        payload = json.loads(base64.urlsafe_b64decode(payload_b64))
        return {
            "sub": payload.get("sub", "anonymous"),
            "email": payload.get("email"),
            "name": payload.get("name"),
            "preferred_username": payload.get("preferred_username"),
        }
    except Exception:
        return {"sub": "anonymous"}


@router.post("/logout", include_in_schema=False)
async def logout(request: Request, response: Response):
    """Logout and clear session.

    Redirects to Keycloak end_session_endpoint.
    """
    keycloak_url = request.app.state.keycloak_url.rstrip("/")
    realm = request.app.state.keycloak_realm
    client_id = request.app.state.keycloak_client_id

    id_token = request.cookies.get("id_token") or ""
    post_logout_redirect = request.query_params.get(
        "post_logout_redirect_uri", "/"
    )

    # Build Keycloak logout URL
    params = {
        "client_id": client_id,
        "redirect_uri": post_logout_redirect,
    }
    if id_token:
        params["id_token_hint"] = id_token

    logout_url = f"{keycloak_url}/realms/{realm}/protocol/openid-connect/logout?{urllib.parse.urlencode(params)}"

    return RedirectResponse(url=logout_url, status_code=302)
