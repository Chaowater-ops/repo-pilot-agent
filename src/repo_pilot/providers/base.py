"""Provider abstractions for chat-completions models."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class ProviderError(RuntimeError):
    """Raised when a provider call fails."""


@dataclass
class ChatResult:
    """Normalized chat-completions response."""

    content: str
    raw: dict[str, Any]


class ChatProvider(Protocol):
    """Minimal interface required by the agent pipeline."""

    def chat(self, messages: list[dict[str, str]]) -> ChatResult:
        """Send chat messages and return assistant content."""
