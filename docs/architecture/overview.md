# Architecture overview

## Architectural style
Start with a **modular monolith** and a separately executed background worker. This gives clear boundaries and independent worker scaling without premature distributed-system overhead.

## Logical components
1. **Web application** — document workspace, upload, search, and chat.
2. **API** — authentication, authorization, document lifecycle, query orchestration.
3. **Worker** — asynchronous extraction, OCR, normalization, chunking, and indexing.
4. **Document engine** — parsers and OCR adapters; produces normalized document representations.
5. **RAG engine** — chunking, embedding, retrieval, ranking, and citation assembly.
6. **Provider adapters** — LLM and embedding vendor abstractions.
7. **PostgreSQL + pgvector** — transactional metadata and vector index.
8. **Redis** — task broker, results, and short-lived cache.
9. **Object storage** — originals and artifacts; local filesystem initially.

## Ingestion
Authenticate and authorize; validate size, extension, signature, and content type; store original bytes and checksum; create document/job records; enqueue processing; extract layout, text, and tables; invoke OCR when needed; normalize with page/section provenance; chunk; embed and index; record a safe terminal job state.

## Query
Authenticate and enforce document access filters; normalize query and filters; retrieve with vector and keyword search; fuse and optionally rerank; assemble bounded context with provenance; generate an evidence-constrained answer; return document/page/chunk citations; record latency and usage without logging raw document text by default.

## Core entities
- `documents`: owner/tenant, filename, content type, checksum, storage key, status, timestamps.
- `document_pages`: page number, extracted text, extraction metadata.
- `document_chunks`: document/page reference, section path, text, token count, metadata.
- `embeddings`: chunk reference, model identifier, vector.
- `processing_jobs`: status, attempt count, timestamps, safe error details.
- `query_events`: request metadata and evaluation/latency measurements.

## Cross-cutting requirements
Tenant-aware authorization; encryption in deployed environments; file size/content validation; malware scanning integration; idempotent processing and retry limits; explicit retention/deletion; prompt-injection defenses (document text is untrusted data); citation completeness and abstention when evidence is insufficient; structured logs without secrets or raw document text.
