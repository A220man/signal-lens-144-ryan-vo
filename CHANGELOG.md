# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.11.0] - 2026-12-10

### Added
- OIDC Keycloak authentication with SPA PKCE:
  - `POST /api/auth/login` - Initiate Keycloak login with PKCE code verifier/challenge
  - `POST /api/auth/token-exchange` - Exchange authorization code for access/id tokens
  - `GET /api/auth/me` - Return current user info from decoded ID token
  - `POST /api/auth/logout` - Clear session and redirect to Keycloak logout
  - PKCE code verifier/challenge generation (S256 method)
  - In-memory PKCE verifier storage (production: Redis/DB)
  - UserInfo model with sub, email, name, preferred_username

### Modified
- `backend/app/main.py` - Added auth router inclusion and Keycloak config in app state
- `backend/app/api/auth.py` - New OIDC authentication module
- `backend/app/models/user.py` - New User model for database
- `feature-plan.json` - Updated oidc-auth status to done
- `PLAN.md` - Updated oidc-auth status to done

### Security
- PKCE (Proof Key for Code Exchange) prevents authorization code interception
- Stateless token handling with JWT validation recommended for production
- Session fixation protection via PKCE code verifier rotation

Partial code published for continued development. Known issues: STATUS.md.

## [1.11.0] - 2026-12-10

### Added
- OIDC Keycloak authentication with SPA PKCE:
  -  - Initiate Keycloak login with PKCE code verifier/challenge
  -  - Exchange authorization code for access/id tokens
  -  - Return current user info from decoded ID token
  -  - Clear session and redirect to Keycloak logout
  - PKCE code verifier/challenge generation (S256 method)
  - In-memory PKCE verifier storage (production: Redis/DB)
  - UserInfo model with sub, email, name, preferred_username

### Modified
-  - Added auth router inclusion and Keycloak config in app state
-  - New OIDC authentication module
-  - New User model for database
-  - Updated oidc-auth status to done
-  - Updated oidc-auth status to done

### Security
- PKCE (Proof Key for Code Exchange) prevents authorization code interception
- Stateless token handling with JWT validation recommended for production
- Session fixation protection via PKCE code verifier rotation

Partial code published for continued development. Known issues: STATUS.md.

# Changelog

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

- **Fixed**: `total_prompts` counts distinct `prompt_id` values, not transcript event
  rows; `opens_per_100` is now normalized per prompt. Multi-event prompts previously
  inflated the denominator and deflated the open rate.
- **Added**: `POST /api/hooks/compare` exposes before/after metric deltas over HTTP.
- **Added**: `backend/tests/test_hooks_prompt_counting.py` covering distinct-prompt
  normalization and the compare endpoint.
- **Corrected**: PLAN.md no longer cites the nonexistent
  `backend/app/models/transcript.py`.
- **Known issues**: hook-effectiveness-analyzer stays in_progress; no independent
  review of this checkpoint. See STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

- **Added**: Local transcript JSONL upload endpoint `POST /api/hooks/ingest-file`.
- **Added**: Targeted synthetic JSONL ingest test with blank-line handling.
- **Known issues**: hook-effectiveness-analyzer remains in_progress; see STATUS.md.

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — hook-effectiveness-analyzer checkpoint

- **Added**: Hook effectiveness measurement from transcripts
  - `POST /api/hooks/ingest` - Ingest transcript logs (JSONL format)
  - `GET /api/hooks/effectiveness` - Compute opens-per-100-prompts for main vs subagent sessions
  - `TranscriptEntry` model: prompt_id, session_type, event_type, optional metadata
  - `OpensMetrics` model: total_prompts, open_count, opens_per_100, router_count, playbook_count, principle_count
  - In-memory transcript store with `reset_hook_store()` utility
- **Added**: Test suite for hook effectiveness
  - `backend/tests/test_hooks_ingest.py` - Ingest endpoint tests
  - `backend/tests/test_hooks_effectiveness.py` - Effectiveness metrics tests
  - `backend/tests/conftest.py` - Test isolation fixtures
- **Modified**: `backend/app/main.py` - Added hooks router inclusion
- **Modified**: `feature-plan.json` - Updated current_feature to hook-effectiveness-analyzer, added test paths

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- FastAPI backend with health endpoint (`/api/health`)
- React + TypeScript + Vite frontend with health dashboard
- Docker Compose with backend, frontend, and Keycloak services
- SQLite persistent storage with SQLAlchemy
- CORS configuration for local development
- Backend pytest test for health endpoint
- Frontend vitest test for App component
- MIT License
- Comprehensive README with architecture diagram
- .env.example with all configuration options
- .gitignore excluding dependencies, build outputs, secrets

### Security
- OIDC Keycloak authentication configured (SPA PKCE flow)
- Demo mode with localhost binding and production refusal
- Non-root Docker users
- Healthchecks on all services

### Changed
- Agent workflow orchestration engine implemented:
  - POST /api/workflows creates a workflow run with provider-qualified reviewers (claude/codex)
  - GET /api/workflows/{id} returns status and collected reviews
  - Cross-provider dispatch: claude -> codex exec, codex -> claude -p
  - Incomplete verdict when any reviewer fails
  - In-memory workflow store with async background execution
- Workflow models: Provider (CLAUDE/CODEX), ReviewStatus, WorkflowStatus, Reviewer, Review, WorkflowCreate, WorkflowRun, WorkflowRunResponse
- Backend tests for workflow endpoints (test_create_workflow, test_get_workflow, test_get_nonexistent_workflow)

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Added
- FastAPI backend with health endpoint (`/api/health`)
- React + TypeScript + Vite frontend with health dashboard
- Docker Compose with backend, frontend, and Keycloak services
- SQLite persistent storage with SQLAlchemy
- CORS configuration for local development
- Backend pytest test for health endpoint
- Frontend vitest test for App component
- MIT License
- Comprehensive README with architecture diagram
- .env.example with all configuration options
- .gitignore excluding dependencies, build outputs, secrets

### Security
- OIDC Keycloak authentication configured (SPA PKCE flow)
- Demo mode with localhost binding and production refusal
- Non-root Docker users
- Healthchecks on all services

### Changed
- Agent workflow orchestration engine implemented:
  - POST /api/workflows creates a workflow run with provider-qualified reviewers (claude/codex)
  - GET /api/workflows/{id} returns status and collected reviews
  - Cross-provider dispatch: claude -> codex exec, codex -> claude -p
  - Incomplete verdict when any reviewer fails
  - In-memory workflow store with async background execution
- Workflow models: Provider (CLAUDE/CODEX), ReviewStatus, WorkflowStatus, Reviewer, Review, WorkflowCreate, WorkflowRun, WorkflowRunResponse
- Backend tests for workflow endpoints (test_create_workflow, test_get_workflow, test_get_nonexistent_workflow)

Partial code published for continued development. Known issues: STATUS.md.

## [1.2.0] - 2024-10-24

### Added
- FastAPI backend with health endpoint (`/api/health`)
- React + TypeScript + Vite frontend with health dashboard
- Docker Compose with backend, frontend, and Keycloak services
- SQLite persistent storage with SQLAlchemy
- CORS configuration for local development
- Backend pytest test for health endpoint
- Frontend vitest test for App component
- MIT License
- Comprehensive README with architecture diagram
- .env.example with all configuration options
- .gitignore excluding dependencies, build outputs, secrets

### Security
- OIDC Keycloak authentication configured (SPA PKCE flow)
- Demo mode with localhost binding and production refusal
- Non-root Docker users
- Healthchecks on all services
