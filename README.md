# Enterprise Document Intelligence

A modular document intelligence platform for extracting structured information from enterprise documents and building citation-grounded retrieval-augmented generation (RAG) workflows.

The project is being developed in small, reviewable milestones. The current implementation establishes the FastAPI service and PostgreSQL data foundation; document ingestion and RAG capabilities are planned next.

## Project status

| Capability | Status |
|---|---|
| Python project foundation | Implemented |
| FastAPI application and health endpoints | Implemented |
| PostgreSQL configuration and SQLAlchemy session utilities | Implemented |
| Document and processing-job models | Implemented |
| Alembic initial schema migration | Implemented |
| Document upload and local storage | Planned |
| Background processing workflow | Planned |
| PDF/DOCX extraction and OCR | Planned |
| Structure-aware chunking and embeddings | Planned |
| Hybrid retrieval, reranking, and citations | Planned |
| Web application | Scaffold |

## What the platform is intended to do

- Accept PDFs, scanned documents, images, and other business files.
- Extract text, layout, headings, sections, and tables.
- Preserve page-level and section-level provenance.
- Normalize extracted content into a consistent representation.
- Prepare content for retrieval through structure-aware chunking and metadata enrichment.
- Combine lexical and semantic retrieval.
- Generate evidence-grounded answers with references to source documents.

These are product goals, not a claim that all capabilities are currently available.

## Architecture

The initial design is a modular monolith with a separately executed background worker. This keeps application boundaries clear without introducing distributed-system complexity prematurely.

```mermaid
flowchart LR
    Client[Client] --> API[FastAPI API]
    API --> DB[(PostgreSQL)]
    API -. planned task enqueue .-> Redis[(Redis)]
    Redis -. planned task consumption .-> Worker[Background Worker]
    Worker -. planned metadata updates .-> DB
    Worker -. planned file access .-> Storage[Document Storage]
```

The API, PostgreSQL configuration, database models, and initial migration are implemented. The worker, document storage integration, and processing pipeline are planned.

See [Architecture Overview](docs/architecture/overview.md) for component responsibilities, current data model, and target ingestion/query flows.

## Technology

- **Backend:** Python 3.12+, FastAPI, SQLAlchemy
- **Database and migrations:** PostgreSQL, Alembic
- **Task infrastructure:** Redis; Celery dependency available for future worker integration
- **Vector search:** pgvector (planned; the local PostgreSQL image includes the extension-capable distribution)
- **Frontend:** Next.js and TypeScript (scaffold)
- **Quality:** pytest, Ruff, GitHub Actions
- **Local infrastructure:** Docker Compose

## Repository layout

```text
apps/
  web/                    # Frontend scaffold
services/
  api/                    # FastAPI application, database utilities and models
  worker/                 # Background worker boundary (planned)
packages/
  document_engine/        # Parsing and OCR boundary (planned)
  rag_engine/             # Chunking and retrieval boundary (planned)
  llm_providers/          # LLM and embedding adapters (planned)
  shared/                 # Shared components
infrastructure/            # Infrastructure configuration
migrations/                # Alembic environment and schema revisions
tests/
  unit/
docs/
  architecture/
  development-plan.md
docker-compose.yml
pyproject.toml
.env.example
```

Some directories are placeholders for upcoming milestones; their presence does not imply the corresponding functionality is implemented.

## Run locally

### Requirements

- Python 3.12 or newer
- Docker with Docker Compose

### Install dependencies

From the repository root:

```bash
python -m pip install -e ".[api,dev]"
```

### Configure the environment

```bash
cp .env.example .env
```

The example configuration is intended for local development. Change credentials and secrets before using any shared or deployed environment.

### Start local infrastructure

```bash
docker compose up -d postgres redis
```

PostgreSQL is exposed on port 5432 and Redis on port 6379 by the Compose configuration.

### Apply database migrations

```bash
alembic upgrade head
```

### Start the API

```bash
uvicorn services.api.main:app --reload
```

The API is available at http://localhost:8000.

## Health endpoints

| Endpoint | Purpose |
|---|---|
| `GET /health` | Confirms that the API process is responding. |
| `GET /health/ready` | Executes a simple PostgreSQL query and reports database readiness. |

The readiness endpoint does not currently check Redis or background-worker availability.

## Tests and code quality

Run unit tests:

```bash
pytest
```

Run Ruff:

```bash
ruff check .
```

Run both checks before proposing a change. Check the latest [GitHub Actions runs](https://github.com/itsvimal24/enterprise-document-intelligence/actions) for the current CI result.

## Development roadmap

1. **Document upload:** validate files, store originals, calculate checksums, and persist metadata.
2. **Processing lifecycle:** create and track processing jobs with explicit states and retry behavior.
3. **Extraction:** parse PDF/DOCX content and add an OCR path for scanned documents.
4. **Normalization:** preserve reading order, page numbers, section paths, and table structure.
5. **Indexing:** add structure-aware chunking, embeddings, and vector storage.
6. **Retrieval:** implement semantic and keyword search, fusion, metadata filters, and reranking.
7. **Grounded answers:** generate responses with source citations and insufficient-evidence handling.
8. **Web experience:** build the document workspace and end-to-end user flow.
9. **Quality and operations:** add evaluation, observability, and security hardening.

See [Development Plan](docs/development-plan.md) for milestone deliverables and acceptance criteria.

## Engineering principles

- Preserve source structure and provenance throughout the pipeline.
- Keep HTTP concerns, document processing, and retrieval responsibilities separated.
- Prefer idempotent processing and explicit job states.
- Keep model and provider integrations behind replaceable interfaces.
- Treat uploaded document content as untrusted input.
- Add tests alongside each meaningful increment.
- Avoid introducing infrastructure before the use case requires it.

## License

No license has been selected yet. Until one is added, the repository's default copyright applies.
