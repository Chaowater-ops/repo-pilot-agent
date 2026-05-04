# Long-Context Evaluation Usage Plan

This document explains how RepoPilot can use a large amount of model access during a realistic 30-day development and evaluation cycle.

## Primary workloads

### 1. Repository understanding

RepoPilot loads relevant code chunks and asks the model to explain architecture, identify risks, and suggest implementation plans.

Estimated usage:

- 100 to 300 requests per day
- 20K to 60K input tokens per request
- 2K to 6K output tokens per request

### 2. Coding task planning

RepoPilot asks the model to convert requirements into implementation steps, patch plans, tests, and review notes.

Estimated usage:

- 100 to 400 requests per day
- 15K to 80K input tokens per request
- 3K to 8K output tokens per request

### 3. Documentation and RAG Q&A

RepoPilot answers questions over product specs, design documents, and engineering notes.

Estimated usage:

- 50 to 200 requests per day
- 10K to 50K input tokens per request
- 1K to 5K output tokens per request

### 4. Evaluation and regression testing

The project can rerun the same question set over different code/document snapshots to evaluate answer stability and source-grounding quality.

Estimated usage:

- 50 to 150 requests per day
- 20K to 80K input tokens per request
- 2K to 8K output tokens per request

## Why high-volume access is useful

This is not a one-prompt demo. A meaningful evaluation requires repeated long-context calls across multiple tasks, repository snapshots, prompt variants, and answer-quality checks.

## Planned deliverables after provider access

- Public GitHub repository updates.
- Provider configuration tutorial.
- Demo transcripts and screenshots.
- Evaluation notes from coding/document workflows.
- Issue tracker entries for integration feedback.
- Optional benchmark notes comparing long-context behavior across providers.
