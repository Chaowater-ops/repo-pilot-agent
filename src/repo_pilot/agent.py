"""Agent pipeline: retrieve context, build prompt, call a provider."""

from __future__ import annotations

from dataclasses import dataclass

from repo_pilot.providers.base import ChatProvider
from repo_pilot.retrieve import LocalIndex, RetrievedChunk, format_context

SYSTEM_PROMPT = """You are RepoPilot, a precise coding and document assistant.
Use the provided repository/document context to answer the user.
Rules:
- Cite file paths and line ranges when possible.
- Separate facts from assumptions.
- If the context is insufficient, say what is missing.
- Prefer concrete implementation steps, not generic advice.
"""


@dataclass
class AgentAnswer:
    """Answer plus retrieval metadata."""

    answer: str
    retrieved: list[RetrievedChunk]
    prompt_messages: list[dict[str, str]]


def build_messages(question: str, context: str) -> list[dict[str, str]]:
    """Build chat-completions messages."""

    user_prompt = f"""Repository/document context:

{context}

User question:
{question}
"""
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]


def mock_answer(question: str, retrieved: list[RetrievedChunk]) -> str:
    """Deterministic offline answer for demos, CI, and screenshots."""

    sources = ", ".join(
        f"{item.chunk.path}:{item.chunk.start_line}-{item.chunk.end_line}" for item in retrieved[:4]
    )
    return (
        "Mock RepoPilot answer:\n"
        f"The question was: {question}\n\n"
        "The local retriever found relevant project context. "
        f"Top sources: {sources or 'none'}.\n\n"
        "In live mode, this prompt is sent to the configured provider through an "
        "OpenAI-compatible chat-completions API. This offline response is intended "
        "for tests and GitHub demos."
    )


def answer_question(
    index: LocalIndex,
    question: str,
    *,
    provider: ChatProvider | None = None,
    top_k: int = 6,
    max_context_chars: int = 24000,
    mock: bool = False,
) -> AgentAnswer:
    """Answer a question using retrieved context and a chat provider."""

    retrieved = index.retrieve(question, top_k=top_k)
    context = format_context(retrieved, max_chars=max_context_chars)
    messages = build_messages(question, context)

    if mock:
        return AgentAnswer(
            answer=mock_answer(question, retrieved),
            retrieved=retrieved,
            prompt_messages=messages,
        )

    if provider is None:
        raise ValueError("provider is required when mock=False")

    result = provider.chat(messages)
    return AgentAnswer(answer=result.content, retrieved=retrieved, prompt_messages=messages)
