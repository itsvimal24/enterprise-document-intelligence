# ADR 0002: Use PostgreSQL with pgvector initially

- **Status:** Accepted
- **Decision:** Store relational metadata and initial vector embeddings in PostgreSQL with pgvector.
- **Context:** One database simplifies local setup, consistency, filtering, and operations while retrieval workloads are validated.
- **Consequences:** Benchmark index types, filtering, and query performance with representative data. Reconsider a dedicated vector database only when measured scale or feature requirements justify the operational cost.
