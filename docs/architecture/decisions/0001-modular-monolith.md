# ADR 0001: Start with a modular monolith

- **Status:** Accepted
- **Decision:** Build API and domain capabilities as a modular Python application, with a separately run worker process.
- **Context:** Background processing and clear boundaries are needed, but early microservices add operational complexity before scale requires them.
- **Consequences:** Shared code stays in explicit packages; API and worker can be deployed independently later. Revisit service extraction only when scaling, ownership, or reliability requirements justify it.
