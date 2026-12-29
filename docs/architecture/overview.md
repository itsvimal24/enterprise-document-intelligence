# Architecture overview

## Architectural approach

The platform starts as a **modular monolith** with a separately executed background worker. The API owns HTTP concerns and orchestration; document processing and retrieval logic will live behind package boundaries. This keeps the design extensible without introducing independently deployed services prematurely.

The current implementation covers the FastAPI application and the first PostgreSQL schema. Upload, worker, extraction, indexing, and query flows below are target architecture unless explicitly marked implemented.

## Visual diagrams

### System architecture

![System architecture](diagrams/system-architecture.svg)

The API, PostgreSQL configuration, database models, and initial migration are implemented. Redis is available in local Compose; queue integration, worker execution, and document storage integration are planned.

### Current database model

The initial schema contains `documents` and `processing_jobs`. A document can have multiple processing jobs. Deleting a document cascades to its associated jobs.

| Entity | Key fields | Notes |
|---|---|---|
| `documents` | id, filename, content_type, storage_key, file_size_bytes, sha256_checksum, status, timestamps | Storage key is unique; checksum currently has a non-unique index. |
| `processing_jobs` | id, document_id, job_type, status, attempt_count, error_message, timestamps | Foreign key references documents with cascade deletion. |

### Planned document ingestion

![Document ingestion flow](diagrams/document-ingestion.svg)

This is the intended workflow, not current runtime behavior. The upload endpoint, storage adapter, queue integration, and extraction pipeline have not been implemented.

### Planned RAG query flow

![RAG query flow](diagrams/rag-query-flow.svg)

The retrieval and answer-generation path is planned. Document-level access filters must be enforced before retrieved content is added to a prompt.

## Component responsibilities

| Component | Responsibility | Status |
|---|---|---|
| Web application | Document workspace, upload, search, and chat | Scaffold |
| API | HTTP endpoints and orchestration | FastAPI app and health endpoints implemented |
| Runtime configuration | Environment-based settings | Implemented |
| Database layer | Engine, sessions, ORM base, and models | Implemented |
| PostgreSQL | Document and processing-job metadata | Initial migration implemented |
| Redis | Broker and task infrastructure | Available in local Compose; application integration planned |
| Background worker | Asynchronous document processing | Planned |
| Document engine | Parsing, OCR, layout, and table extraction | Planned |
| RAG engine | Chunking, embeddings, retrieval, and citations | Planned |
| Provider adapters | LLM and embedding provider abstraction | Planned |
| Document storage | Original files and derived artifacts | Planned |

## Data and provenance

The initial database schema stores document metadata and processing-job state. Future schema additions are expected to represent:

- Extracted pages and layout metadata.
- Normalized sections, paragraphs, and tables.
- Chunks with page numbers and section paths.
- Embeddings with model identifiers and vector dimensions.
- Query events and evaluation measurements.

Page and section provenance should be retained from extraction through normalization, chunking, retrieval, and answer generation so citations can point back to source material.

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
