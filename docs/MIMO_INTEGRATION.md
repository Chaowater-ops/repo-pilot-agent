# Xiaomi MiMo Integration

RepoPilot is provider-agnostic at the architecture level. The first complete live adapter targets Xiaomi MiMo through an OpenAI-compatible chat-completions interface.

## Configuration

```bash
export REPO_PILOT_PROVIDER="mimo"
export XIAOMI_MIMO_API_KEY="your_api_key_here"
export MIMO_BASE_URL="https://api.xiaomimimo.com/v1"
export MIMO_MODEL="mimo-v2.5-pro"
```

Optional generation settings:

```bash
export MIMO_TEMPERATURE="0.2"
export MIMO_MAX_OUTPUT_TOKENS="4096"
export MIMO_TIMEOUT_SECONDS="120"
```

## Runtime flow

1. RepoPilot retrieves source-grounded context from the local index.
2. The prompt builder creates a standard `messages` array.
3. The MiMo adapter sends the request to `/chat/completions`.
4. RepoPilot prints the answer and optionally shows retrieved sources.

## Example

```bash
repo-pilot ingest --path examples/sample_docs --output .repo_pilot_index

repo-pilot ask \
  --index .repo_pilot_index \
  --question "What architecture risks should be addressed before adding vector search?" \
  --show-sources
```

## Why MiMo is a good first provider

The target workflow needs long-context reasoning, code understanding, structured instruction following, and multi-step planning. MiMo is therefore a natural first provider to evaluate in this repository-analysis and coding-agent setting.

## Implementation boundary

The rest of RepoPilot does not depend on MiMo-specific classes. This keeps the system clean:

- retrieval is provider-independent;
- prompt construction is provider-independent;
- mock mode is provider-independent;
- MiMo-specific logic is isolated in `src/repo_pilot/providers/mimo.py`.
