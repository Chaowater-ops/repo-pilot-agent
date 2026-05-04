# RepoPilot Agent

RepoPilot is a local-first long-context development agent for understanding repositories, design documents, and engineering notes. It indexes local files, retrieves relevant context, and sends structured prompts to OpenAI-compatible model providers.

The first complete provider adapter targets **Xiaomi MiMo**, because its long-context and coding-oriented capabilities are a strong fit for repository analysis, architecture review, and coding task planning.

## What RepoPilot does

1. **Ingest** source code, Markdown, JSON, YAML, and text files.
2. **Chunk and index** content into a lightweight local retrieval index.
3. **Retrieve** relevant context for a question using a BM25-style lexical retriever.
4. **Build structured prompts** with source references and line ranges.
5. **Call a model provider** through an OpenAI-compatible chat-completions interface.
6. **Generate a project report** that summarizes implementation status, indexed content, and evaluation plans.

RepoPilot is intentionally small enough to audit, but structured like a real developer tool: local indexing, provider abstraction, CLI, tests, CI, sample docs, and implementation notes.

## Why this is useful

Large repositories and long engineering documents often exceed the practical limits of manual review. RepoPilot gives developers a repeatable workflow for:

- repository understanding;
- architecture review;
- long-document Q&A;
- coding task planning;
- bug-risk identification;
- regression-style prompt evaluation;
- comparing long-context model behavior across providers.

## Repository structure

```text
.
├── src/repo_pilot/
│   ├── agent.py              # prompt builder and answer pipeline
│   ├── cli.py                # command-line interface
│   ├── config.py             # provider configuration
│   ├── ingest.py             # file loading, chunking, index writing
│   ├── report.py             # project report generator
│   ├── retrieve.py           # BM25-style retrieval
│   └── providers/
│       ├── base.py           # provider protocol and result type
│       └── mimo.py           # Xiaomi MiMo adapter
├── docs/
│   ├── ARCHITECTURE.md
│   ├── MIMO_INTEGRATION.md
│   ├── ORBIT_APPLICATION.md
│   └── USAGE_PLAN.md
├── examples/sample_docs/
├── tests/
├── .github/workflows/ci.yml
├── .env.example
├── pyproject.toml
└── README.md
```

## Quick start

### 1. Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

If your shell does not like the quoted extra above, use:

```bash
pip install -e .
pip install pytest ruff
```

### 2. Configure a provider

For Xiaomi MiMo, create a `.env` file or export environment variables:

```bash
export XIAOMI_MIMO_API_KEY="your_api_key_here"
export MIMO_MODEL="mimo-v2.5-pro"
export MIMO_BASE_URL="https://api.xiaomimimo.com/v1"
```

RepoPilot uses `/chat/completions` under the configured base URL.

### 3. Index the sample docs

```bash
repo-pilot ingest --path examples/sample_docs --output .repo_pilot_index
```

### 4. Ask a question

```bash
repo-pilot ask \
  --index .repo_pilot_index \
  --question "What is the planned architecture and why does it need long-context reasoning?"
```

Without an API key, use deterministic mock mode:

```bash
repo-pilot ask \
  --index .repo_pilot_index \
  --question "What is the planned architecture?" \
  --mock
```

### 5. Generate a project report

```bash
repo-pilot report --index .repo_pilot_index --output provider_evaluation_report.md
```

The generated report can be used as proof material for model-provider evaluation, integration demos, or grant/application submissions.

## Development

```bash
pytest
ruff check src tests
```

CI runs the same checks on GitHub Actions.

## Privacy notes

RepoPilot indexes local files. Do not run it on folders containing secrets unless you have reviewed the files. The default ignore rules skip common folders such as `.git`, `.venv`, `node_modules`, and build outputs, but application-specific secrets should still be excluded manually.

## License

MIT
