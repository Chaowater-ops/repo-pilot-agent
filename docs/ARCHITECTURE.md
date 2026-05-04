# Architecture

RepoPilot is intentionally simple enough to audit, but structured enough to show a realistic path toward a production long-context developer agent.

## Pipeline

```text
Local repository/docs
   │
   ▼
File loader
   │
   ▼
Line-aware chunker
   │
   ▼
Local JSON index
   │
   ▼
BM25-style retrieval
   │
   ▼
Prompt builder
   │
   ▼
OpenAI-compatible provider adapter
   │
   ▼
Grounded answer with source references
```

## Components

### `ingest.py`

Indexes source files and documentation. It skips common dependency and build directories, chunks files by line, tokenizes each chunk, and writes `.repo_pilot_index/index.json`.

### `retrieve.py`

Loads the JSON index and scores chunks with a BM25-style lexical retrieval algorithm. This avoids external infrastructure and keeps demos easy to run on any developer machine.

### `agent.py`

Builds a structured prompt with retrieved context and user instructions. It supports both live provider mode and deterministic mock mode.

### `providers/base.py`

Defines the minimal provider contract required by the agent pipeline. A provider only needs to implement a `chat(messages)` method that returns normalized assistant content.

### `providers/mimo.py`

Implements the Xiaomi MiMo OpenAI-compatible provider adapter. The adapter keeps MiMo-specific API details isolated from the rest of the project.

### `report.py`

Generates a Markdown project report. This makes the GitHub repository useful as proof material for provider evaluation, integration demos, and application submissions.

## Why local retrieval first

The first version uses lexical retrieval because:

- it has no database dependency;
- it is deterministic for tests and demos;
- it works offline;
- it can later be swapped for embeddings or hybrid search;
- it keeps the live model focused on reasoning, planning, and synthesis.

## Planned extensions

1. Streaming response support.
2. GitHub Pull Request review mode.
3. Vector retrieval adapter.
4. Long-context benchmark suite.
5. Web UI for non-technical demos.
6. Evaluation logs for comparing multiple OpenAI-compatible providers.
