# AI Platform API

FastAPI backend exposing the recruiter cockpit endpoints, persisting candidate/job data in Postgres + pgvector, and orchestrating agent workflows.

## Setup
1. Install Poetry (`pip install poetry`).
2. `poetry install`
3. Copy `.env.example` to `.env` and set database + API keys.
4. Run `poetry run uvicorn ai_platform_api.main:app --reload`

## Key Components
- `ai_platform_api/config.py` – environment + secrets.
- `ai_platform_api/database.py` – SQLAlchemy engine + session helpers.
- `ai_platform_api/models` – ORM + pydantic schemas sharing pgvector embeddings.
- `ai_platform_api/connectors` – ATS connector abstractions (Greenhouse, Lever, Bullhorn).
- `ai_platform_api/agents` – Intake, sourcing, ranking agents backed by LLM/tooling.
- `ai_platform_api/workflows` – Temporal starter hooks so API can trigger background orchestration.
- `ai_platform_api/routers` – Versioned HTTP routes consumed by cockpit + candidate channels.
