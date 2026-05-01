"""ollama-control-plane との結合テスト。OCP_API_KEY 環境変数が必要。"""
import os
import pytest
import asyncio

pytestmark = pytest.mark.skipif(
    not os.environ.get("OCP_API_KEY"),
    reason="OCP_API_KEY が設定されていません",
)


@pytest.mark.asyncio
async def test_model_gateway_chat():
    from app.supervisor.model_gateway import ModelGateway
    from app.core.config import settings

    gw = ModelGateway()
    response = await gw.chat(
        model=settings.model_coder,
        messages=[
            {"role": "user", "content": "こんにちは。1+1は？"},
        ],
    )
    await gw.aclose()
    assert isinstance(response, str)
    assert len(response) > 0
    print(f"\nOCP response: {response[:200]}")


@pytest.mark.asyncio
async def test_model_gateway_planner():
    from app.supervisor.model_gateway import ModelGateway
    from app.core.config import settings

    gw = ModelGateway()
    response = await gw.chat(
        model=settings.model_planner,
        messages=[
            {"role": "system", "content": "あなたはソフトウェアエンジニアです。"},
            {"role": "user", "content": "Pythonで Hello World を表示するコードを書いて"},
        ],
    )
    await gw.aclose()
    assert "print" in response.lower() or "hello" in response.lower()
