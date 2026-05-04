"""Configuration helpers for RepoPilot providers."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class ProviderConfig:
    """Runtime configuration loaded from environment variables."""

    provider: str = "mimo"
    api_key: str | None = None
    base_url: str = "https://api.xiaomimimo.com/v1"
    model: str = "mimo-v2.5-pro"
    temperature: float = 0.2
    max_output_tokens: int = 4096
    timeout_seconds: float = 120.0

    @property
    def chat_completions_url(self) -> str:
        """Return the OpenAI-compatible chat-completions URL."""

        return f"{self.base_url.rstrip('/')}/chat/completions"


def load_config() -> ProviderConfig:
    """Load config from .env and process environment variables."""

    load_dotenv()
    provider = os.getenv("REPO_PILOT_PROVIDER", "mimo").lower()
    return ProviderConfig(
        provider=provider,
        api_key=os.getenv("XIAOMI_MIMO_API_KEY") or os.getenv("MIMO_API_KEY"),
        base_url=os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1"),
        model=os.getenv("MIMO_MODEL", "mimo-v2.5-pro"),
        temperature=float(os.getenv("MIMO_TEMPERATURE", "0.2")),
        max_output_tokens=int(os.getenv("MIMO_MAX_OUTPUT_TOKENS", "4096")),
        timeout_seconds=float(os.getenv("MIMO_TIMEOUT_SECONDS", "120")),
    )
