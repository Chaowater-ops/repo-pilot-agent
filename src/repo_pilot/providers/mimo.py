"""Xiaomi MiMo OpenAI-compatible provider adapter."""

from __future__ import annotations

from typing import Any

import httpx

from repo_pilot.config import ProviderConfig
from repo_pilot.providers.base import ChatResult, ProviderError


class MimoProvider:
    """HTTP client for Xiaomi MiMo's OpenAI-compatible chat-completions API."""

    def __init__(self, config: ProviderConfig):
        self.config = config

    def chat(self, messages: list[dict[str, str]]) -> ChatResult:
        """Call MiMo chat completions and return the assistant content."""

        if not self.config.api_key:
            raise ProviderError(
                "Missing XIAOMI_MIMO_API_KEY. Set it in your environment or run with --mock."
            )

        payload: dict[str, Any] = {
            "model": self.config.model,
            "messages": messages,
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_output_tokens,
        }
        headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json",
        }

        try:
            with httpx.Client(timeout=self.config.timeout_seconds) as client:
                response = client.post(
                    self.config.chat_completions_url,
                    headers=headers,
                    json=payload,
                )
                response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise ProviderError(
                f"MiMo API returned HTTP {exc.response.status_code}: {exc.response.text[:1000]}"
            ) from exc
        except httpx.HTTPError as exc:
            raise ProviderError(f"MiMo API request failed: {exc}") from exc

        data = response.json()
        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ProviderError(f"Unexpected MiMo API response shape: {data}") from exc

        return ChatResult(content=content, raw=data)
