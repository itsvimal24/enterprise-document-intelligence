# Architecture overview

## Architectural approach

The platform starts as a **modular monolith** with a separately executed background worker. The API owns HTTP concerns and orchestration; document processing and retrieval logic will live behind package boundaries. This keeps the design extensible without introducing independently deployed services before they are needed.

The current implementation covers the FastAPI application and the first PostgreSQL schema. The upload, worker, extraction, indexing, and query flows below are target architecture unless explicitly marked implemented.

## System architecture

```mermaid
flowchart TB
    User[User or API Client] --> API[FastAPI Application]

    subgraph App["Application"]
        API --> Config[Runtime Configuration]
        API --> DBLayer[SQLAlchemy Database Layer]
    end

    DBLayer --> PG[(PostgreSQL)]

    API -. planned task submission .-> Redis[(Redis)]
    Redis -. planned task consumption .-> Worker[Background Worker]

    subgraph Processing["Planned Processing Components"]
        Worker --> DocEngine[Document Engine]
        DocEngine --> Extract[Parsing and OCR]
        Extract --> Normalize[Structure Normalization]
        Normalize --> Chunk[Chunking]
        Chunk --> Embed[Embedding Provider]
    end

    DocEngine -. planned file access .-> Storage[Document Storage]
    Embed -. planned indexing .-> PGVector[(PostgreSQL + pgvector)]
    Worker -. planned job updates .-> PG
```

### Component status

| Component | Responsibility | Status |
|---|---|---|
| Web application | Document workspace, upload, search, and chat | Scaffold |
| API | HTTP endpoints and application orchestration | FastAPI app and health endpoints implemented |
| Runtime configuration | Environment-based settings | Implemented |
| Database layer | Engine, sessions, ORM base, and models | Implemented |
| PostgreSQL | Document and processing-job metadata | Initial migration implemented |
| Redis | Broker and short-lived task infrastructure | Available in local Compose; application integration planned |
| Background worker | Asynchronous document processing | Planned |
| Document engine | Parsing, OCR, layout, and table extraction | Planned |
| RAG engine | Chunking, embeddings, retrieval, and citation assembly | Planned |
| Provider adapters | LLM and embedding provider abstraction | Planned |
| Document storage | Original files and derived artifacts | Planned |

## Current database model

The initial schema contains `documents` and `processing_jobs`. A document can have multiple processing jobs. Deleting a document cascades to its associated jobs.

```mermaid
erDiagram
    DOCUMENTS ||--o{ PROCESSING_JOBS : has

    DOCUMENTS {
        uuid id PK
        varchar filename
        varchar content_type
        varchar storage_key UK
        bigint file_size_bytes
        varchar sha256_checksum
        varchar status
        datetime created_at
        datetime updated_at
    }

    PROCESSING_JOBS {
        uuid id PK
        uuid document_id FK
        varchar job_type
        varchar status
        integer attempt_count
        text error_message
        datetime started_at
        datetime completed_at
        datetime created_at
    }
```

The checksum currently has a non-unique index; duplicate-file handling is not implemented yet. The storage key is unique. Job state transitions and worker execution are also future work.

## Planned document ingestion flow

```mermaid
flowchart TD
    A[Client submits a document] --> B[Validate size, type, and file signature]
    B --> C[Write original to storage]
    C --> D[Persist document metadata]
    D --> E[Create processing job]
    E --> F[Enqueue background task]
    F --> G[Extract text and layout]
    G --> H{OCR needed?}
    H -- Yes --> I[Run OCR]
    H -- No --> J[Normalize content]
    I --> J
    J --> K[Preserve page and section provenance]
    K --> L[Create structure-aware chunks]
    L --> M[Generate embeddings]
    M --> N[Index chunks]
    N --> O[Complete processing job]
```

This is the intended workflow, not current runtime behavior. The upload endpoint, storage adapter, queue integration, and extraction pipeline have not been implemented.

## Planned query flow

```mermaid
flowchart TD
    A[User question] --> B[Authenticate and authorize]
    B --> C[Normalize query and filters]
    C --> D[Keyword retrieval]
    C --> E[Vector retrieval]
    D --> F[Combine and fuse results]
    E --> F
    F --> G[Optional reranking]
    G --> H[Assemble context with provenance]
    H --> I[Generate evidence-grounded response]
    I --> J[Return answer with citations]
```

The retrieval and answer-generation path is planned. It should enforce document-level access filters before retrieved content is added to a prompt.

## Data and provenance

The initial database schema stores document metadata and processing-job state. Future schema additions are expected to represent:

- Extracted pages and layout metadata.
- Normalized sections, paragraphs, and tables.
- Chunks with page numbers and section paths.
- Embeddings with model identifiers and vector dimensions.
- Query events and evaluation measurements.

Page and section provenance should be retained from extraction through normalization, chunking, retrieval, and answer generation so that citations can point back to source material.

## Cross-cutting requirements

- Enforce tenant and document authorization before retrieval.
- Validate file size, declared type, and file signature.
- Add malware scanning before processing untrusted uploads.
- Encrypt stored documents and secrets in deployed environments.
- Make processing idempotent and bound retry behavior.
- Define explicit retention and deletion behavior for source files and derived data.
- Treat document text as untrusted input and defend against prompt injection.
- Measure retrieval quality, citation coverage, latency, and model usage.
- Avoid logging secrets or raw document content by default.

## Related documentation

- [Project README](../../README.md)
- [Development plan](../development-plan.md)
