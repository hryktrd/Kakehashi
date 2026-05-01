"""LLM を呼び出してコードを生成するモジュール。"""
from __future__ import annotations

import json
from typing import Any

from app.models.issue import IssueTask
from app.models.job import ExecutionJob
from app.supervisor.model_gateway import ModelGateway

CODE_GEN_SYSTEM_PROMPT = """あなたは優秀なソフトウェアエンジニアです。
課題の要件に基づいて実装コードを生成してください。

以下の JSON 形式で返してください:
{
  "files": [
    {"path": "相対パス", "content": "ファイルの全内容"}
  ],
  "commit_message": "コミットメッセージ",
  "pr_title": "PR のタイトル",
  "pr_body": "PR の本文 (Markdown)"
}

JSON のみを返してください。"""


class CodeGenerator:
    def __init__(self, gateway: ModelGateway) -> None:
        self._gateway = gateway

    async def generate(self, issue: IssueTask, job: ExecutionJob) -> dict[str, Any]:
        user_content = f"""課題タイトル: {issue.title}

要件:
{issue.description or '(なし)'}

実装計画:
{job.plan_summary or '(なし)'}

コメント:
{chr(10).join(c.get('body', '') for c in issue.comments) or '(なし)'}
"""
        raw = await self._gateway.chat(
            model=job.selected_model or "qwen2.5-coder:14b",
            messages=[
                {"role": "system", "content": CODE_GEN_SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
        )

        try:
            result = json.loads(raw)
        except json.JSONDecodeError:
            # JSON が取れなかった場合はプレーンテキストとして扱う
            result = {
                "files": [{"path": "generated/output.md", "content": raw}],
                "commit_message": f"feat: {issue.title}",
                "pr_title": issue.title,
                "pr_body": f"課題 #{issue.source_issue_id} の実装\n\n{issue.ai_summary or ''}",
            }
        return result


REVIEW_FIX_SYSTEM_PROMPT = """あなたは優秀なソフトウェアエンジニアです。
レビューコメントを読み、既存コードを修正してください。

修正が必要なファイルのみを以下の JSON 形式で返してください:
{
  "files": [
    {"path": "相対パス", "content": "修正後の全内容"}
  ],
  "commit_message": "修正コミットメッセージ"
}"""


class ReviewFixer:
    def __init__(self, gateway: ModelGateway) -> None:
        self._gateway = gateway

    async def fix(
        self,
        issue: IssueTask,
        job: ExecutionJob,
        review_comments: list[dict],
        current_files: list[dict],
    ) -> dict[str, Any]:
        comments_text = "\n".join(
            f"- [{c.get('path', '')}:{c.get('line', '')}] {c.get('body', '')}"
            for c in review_comments
        )
        files_text = "\n\n".join(
            f"### {f['path']}\n```\n{f['content']}\n```" for f in current_files
        )
        user_content = f"""レビューコメント:
{comments_text}

現在のファイル:
{files_text}
"""
        raw = await self._gateway.chat(
            model=job.selected_model or "qwen2.5-coder:14b",
            messages=[
                {"role": "system", "content": REVIEW_FIX_SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
        )
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {"files": [], "commit_message": "fix: レビュー指摘対応"}
