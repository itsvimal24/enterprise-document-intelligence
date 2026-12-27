# API service

The API is built with FastAPI. HTTP concerns stay in this service; reusable domain logic belongs in the shared packages.

## Run locally

From the repository root, install the API and development dependencies, then start the server:

```bash
python -m pip install -e ".[api,dev]"
uvicorn services.api.main:app --reload
```

The initial health check is available at `GET /health`. It confirms that the API process is responding; it does not yet check database, Redis, or worker availability.
