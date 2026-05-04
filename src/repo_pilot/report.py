"""Generate project and provider-evaluation reports from a local index."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from repo_pilot.retrieve import LocalIndex


def generate_project_report(index: LocalIndex) -> str:
    """Create a markdown report suitable for GitHub proof materials."""

    stats = index.stats
    created_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    files = stats.get("files_indexed", 0)
    chunks = stats.get("chunks_indexed", 0)
    characters = stats.get("total_characters", 0)
    extensions = ", ".join(stats.get("extensions", [])) or "n/a"

    return f"""# RepoPilot Provider Evaluation Report

Generated: {created_at}

## Project name

RepoPilot Agent

## Project summary

RepoPilot is an open-source long-context coding and document assistant. It indexes a local codebase or document folder, retrieves relevant context, and sends a structured prompt to an OpenAI-compatible chat-completions provider.

The first live provider adapter targets Xiaomi MiMo. The broader project is provider-agnostic, which makes it useful for comparing long-context model behavior across coding, architecture-review, and document-reasoning workflows.

## Current implementation status

- Local file ingestion and chunking are implemented.
- Lightweight BM25-style retrieval is implemented.
- Provider abstraction is implemented.
- Xiaomi MiMo provider adapter is implemented.
- Mock mode is implemented for CI, screenshots, and demos without exposing API keys.
- CLI commands are implemented for ingesting, asking questions, and generating this report.
- Tests and GitHub Actions CI are included.

## Indexed demo/project statistics

- Files indexed: {files}
- Chunks indexed: {chunks}
- Characters indexed: {characters}
- File extensions: {extensions}

## Why this project benefits from long-context model access

RepoPilot is designed for repeated long-context and coding-agent workflows rather than one-off chatbot prompts. During development and evaluation, the application repeatedly sends retrieved repository context, task instructions, code excerpts, and generated plans to the model.

Estimated 30-day usage during active evaluation:

- 300 to 1,000 agent requests per day
- 20K to 80K input tokens per request when analyzing repositories or long documents
- 2K to 8K output tokens per request for implementation plans, reviews, patches, and reports
- Multiple evaluation runs across different project snapshots and prompts
- Public demos, tutorials, and benchmark notes for other developers

## Xiaomi MiMo integration

The MiMo adapter uses the following environment variables:

```bash
XIAOMI_MIMO_API_KEY=...
MIMO_BASE_URL=https://api.xiaomimimo.com/v1
MIMO_MODEL=mimo-v2.5-pro
```

The client sends requests to `/chat/completions` with a standard messages array, making it easy to integrate with existing OpenAI-compatible tooling.

## Public contribution plan

1. Publish a clean GitHub example for long-context repository analysis.
2. Provide a reference implementation for OpenAI-compatible provider adapters.
3. Add a repeatable test harness for developer-agent prompts.
4. Publish practical notes on model behavior in coding and document workflows.
5. Add tutorials and benchmark notes based on real usage.

## Next milestones

- Add streaming responses.
- Add optional vector retrieval adapters.
- Add GitHub pull-request review mode.
- Add benchmark scripts for coding-agent tasks.
- Add a small web UI for demos.
- Publish a MiMo integration tutorial with screenshots.
"""


def write_project_report(index: LocalIndex, output_path: str | Path) -> Path:
    """Write the report to disk."""

    path = Path(output_path)
    path.write_text(generate_project_report(index), encoding="utf-8")
    return path
