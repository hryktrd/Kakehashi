"""ollama-control-plane へのモデル推論ゲートウェイ。OpenAI 互換エンドポイントを使用。"""
from __future__ import annotations

import os
from typing import Any

import httpx

from app.core.config import settings


class ModelGateway:
    """ollama-control-plane の /v1/chat/completions エンドポイント経由で推論を実行する。"""

    def __init__(self, base_url: str | None = None, api_key: str | None = None) -> None:
        self._base = (base_url or settings.model_gateway_url).rstrip("/")
        self._api_key = api_key or settings.model_gateway_api_key
        self._client = httpx.AsyncClient(
            timeout=120,
            headers={"Authorization": f"Bearer {self._api_key}"} if self._api_key else {},
        )

    async def chat(
        self,
        model: str,
        messages: list[dict[str, str]],
        **kwargs: Any,
    ) -> str:
        resp = await self._client.post(
            f"{self._base}/v1/chat/completions",
            json={"model": model, "messages": messages, **kwargs},
        )
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]

    async def aclose(self) -> None:
        await self._client.aclose()
