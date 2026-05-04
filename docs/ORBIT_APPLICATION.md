# MiMo Orbit Application Draft

Use this text in the MiMo Orbit application form after replacing bracketed fields. The GitHub repository itself is intentionally positioned as a general developer tool; this application draft explains why Xiaomi MiMo is the first provider to evaluate.

## Project name

RepoPilot Agent

## Project description

RepoPilot Agent is an open-source local-first long-context development assistant. It indexes a local repository or document folder, retrieves relevant context, and sends structured prompts to an OpenAI-compatible model provider.

The project targets real developer workflows: repository understanding, architecture review, coding task planning, document Q&A, bug-risk analysis, and repeated evaluation of long-context model behavior.

Xiaomi MiMo is supported as the first complete live provider adapter because the target use cases require long-context reasoning, code understanding, instruction following, and multi-step planning.

## Current progress

The project already includes:

- Local ingestion and line-aware chunking for code and documents.
- Lightweight BM25-style retrieval.
- Provider abstraction for OpenAI-compatible chat-completions models.
- Xiaomi MiMo provider adapter.
- CLI commands for ingestion, Q&A, and report generation.
- Mock mode for tests, demos, and screenshots without exposing API keys.
- Documentation, tests, CI, and a sample dataset.

GitHub repository:

[Paste GitHub URL]

Demo or screenshots:

[Paste demo URL or screenshots]

## Why Xiaomi MiMo

RepoPilot is built around long-context repository analysis and coding-agent workflows. I plan to use Xiaomi MiMo-V2.5-Pro as the primary model for evaluating repository understanding, architecture reasoning, long-document Q&A, and coding task planning.

The project is provider-agnostic, but the first complete integration targets Xiaomi MiMo through its OpenAI-compatible API. This makes the project a practical public example for developers who want to use MiMo in real software-engineering workflows.

## Expected token demand

During a 30-day development and evaluation cycle, I expect:

- 300 to 1,000 agent requests per day;
- 20K to 80K input tokens per request for repository/document context;
- 2K to 8K output tokens per request for analysis, plans, patches, and reports;
- repeated evaluation over multiple repositories, documents, and prompt variants.

A large Token Plan would allow realistic testing instead of shallow single-prompt trials.

## Contribution to the MiMo ecosystem

If selected, I can contribute:

- A public open-source integration example for MiMo.
- A practical tutorial showing MiMo API usage in a coding/document agent.
- Feedback on MiMo behavior in long-context developer workflows.
- Evaluation notes and demo transcripts.
- Continued development of MiMo-specific examples and tooling.

## Proof materials

- GitHub: [Paste URL]
- Demo: [Paste URL]
- Documentation: [Paste URL]
- MiMo integration notes: [Paste URL to docs/MIMO_INTEGRATION.md]
- Usage plan: [Paste URL to docs/USAGE_PLAN.md]
- Social/blog/video: [Paste URL]
- Team/company/project profile: [Paste URL]
