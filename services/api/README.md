# API service

The API is built with FastAPI. HTTP concerns stay in this service; reusable domain logic belongs in the shared packages.

## Run locally

From the repository root, install the API and development dependencies, then start the server:

```bash
python -m pip install -e ".[api,dev]"
uvicorn services.api.main:app --reload
```

## Database setup

Start PostgreSQL and Redis using Docker Compose:

```bash
docker compose up -d postgres redis
```

Copy `.env.example` to `.env` and adjust the local values if needed. Apply the database schema before using database-backed endpoints:

```bash
alembic upgrade head
```

Create a new migration after changing SQLAlchemy models:

```bash
alembic revision --autogenerate -m "describe the schema change"
```

Review generated migrations before applying them. The API does not create or modify tables automatically at startup.

`GET /health` checks that the API process is responding. `GET /health/ready` checks whether PostgreSQL accepts a simple query. The readiness check does not yet verify Redis or worker availability.
