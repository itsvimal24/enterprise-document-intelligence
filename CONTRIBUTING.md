# Contributing

## Workflow
1. Create a branch from `main`: `feature/<short-name>` or `bugfix/<short-name>`.
2. Keep changes focused and include tests.
3. Run relevant checks locally.
4. Open a pull request into `main`.
5. Merge only through a reviewed, passing pull request.

## Quality expectations
- Python formatting/linting: Ruff.
- Tests: pytest.
- No secrets, private documents, credentials, or generated datasets in commits.
- Update architecture decision records when a meaningful design decision changes.

## Commit messages
Use concise conventional-style messages, for example `feat(api): add document health endpoint`, `feat(ingestion): add secure upload validation`, or `test(rag): cover metadata filtering`.
