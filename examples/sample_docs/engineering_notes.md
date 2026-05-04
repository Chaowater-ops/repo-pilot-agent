# Engineering Notes

## Initial design

The first version uses a local JSON index and BM25-style retrieval. This avoids external database dependencies and keeps the project easy to run in GitHub demos.

## Future retrieval

The retrieval layer should later support vector search and hybrid ranking. The current retriever is intentionally small so developers can inspect the full stack.

## Provider integration

The live mode calls a configured OpenAI-compatible chat-completions provider. The first complete provider adapter targets Xiaomi MiMo and defaults to `mimo-v2.5-pro`, but the architecture keeps provider-specific code isolated.

## Evaluation

Useful evaluation tasks include architecture explanation, bug-risk identification, code review planning, and long-document question answering. Each task should record retrieved sources, prompt size, answer quality, and latency.
