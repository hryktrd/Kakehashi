"""課題本文から要件・曖昧点・実装指示を抽出する。LLM 呼び出しを行う。"""
from __future__ import annotations

import json

from app.models.issue import IssueTask
from app.supervisor.model_gateway import ModelGateway
from app.supervisor.model_router import ModelRouter


ANALYSIS_SYSTEM_PROMPT = """あなたは優秀なソフトウェアエンジニアです。
課題本文とコメントを読み、以下の JSON を返してください。

{
  "summary": "課題の要点を1〜3文で",
  "clarification_questions": ["不足・曖昧な点を質問形式で列挙（最大5件）"],
  "implementation_hint": "実装上のポイントや注意点",
  "estimated_files_touched": ["変更が予想されるファイルやモジュールの推測リスト"]
}

JSON のみを返してください。余分な説明は不要です。"""


class IssueAnalyzer:
    def __init__(self, gateway: ModelGateway, router: ModelRouter) -> None:
        self._gateway = gateway
        self._router = router

    async def analyze(self, issue: IssueTask) -> dict:
        model = self._router.select_model(issue, task_type="plan")
        comments_text = "\n".join(
            f"[{c.get('author', '')}] {c.get('body', '')}" for c in issue.comments
        )
        user_content = f"""タイトル: {issue.title}

説明:
{issue.description or '(なし)'}

コメント:
{comments_text or '(なし)'}"""

        raw = await self._gateway.chat(
            model=model,
            messages=[
                {"role": "system", "content": ANALYSIS_SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
        )

        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            # JSON が取り出せない場合は安全なデフォルトを返す
            return {
                "summary": raw[:500],
                "clarification_questions": [],
                "implementation_hint": "",
                "estimated_files_touched": [],
            }
