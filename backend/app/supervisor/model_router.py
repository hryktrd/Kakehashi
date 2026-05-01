"""モデルルーティング。課題の複雑度に応じて適切なモデルを選択する。"""
from __future__ import annotations

from app.core.config import settings
from app.models.issue import IssueTask


class ModelRouter:
    def select_model(self, issue: IssueTask, task_type: str = "code") -> str:
        """
        task_type: "plan" | "code" | "review"
        """
        if task_type == "plan":
            return settings.model_planner

        description_len = len(issue.description or "")
        comments_len = sum(len(c.get("body", "")) for c in issue.comments)
        total_context = description_len + comments_len

        # Long context or high-risk tasks → fallback model
        if issue.risk_level in ("high", "critical") or total_context > 4000:
            return settings.model_fallback

        return settings.model_coder
