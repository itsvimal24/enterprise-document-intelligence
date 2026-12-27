# Development plan

Work in small, testable daily increments.

| Milestone | Deliverable | Acceptance criteria |
|---|---|---|
| 1. Foundation | Repository, Docker dependencies, API/web skeleton, CI | Clean clone; dependencies start; CI runs |
| 2. Data/API | Schema, migrations, health endpoint | Migration applies; health endpoint tested |
| 3. Upload | Secure upload, storage abstraction, job lifecycle | Valid files accepted; invalid files rejected; status tracked |
| 4. Extraction | PDF/DOCX parsing, OCR path, normalized JSON | Text and page provenance preserved; fixtures tested |
| 5. Indexing | Chunking, embeddings, pgvector | Chunks retain metadata; indexing repeatable |
| 6. Retrieval | Semantic + keyword search, fusion, filters | Relevant results and source metadata returned |
| 7. Answers | RAG orchestration and citations | Answers cite retrieved pages; insufficient evidence handled |
| 8. UI | Document library, upload, chat | End-to-end user flow works locally |
| 9. Quality | Evaluation, metrics, tracing, security | Repeatable evaluation and operational visibility |
| 10. Deployment | Cloud architecture and deployment | Begin only after explicit deployment decision |

Daily review: agree scope, implement a small increment, add tests, run checks, review security, present the diff, then commit after approval.
