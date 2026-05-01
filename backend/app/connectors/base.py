from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class IssueData:
    source_type: str
    source_project_id: str
    source_issue_id: str
    title: str
    description: str
    comments: list[dict[str, Any]] = field(default_factory=list)
    tracker_or_issue_type: str | None = None
    status: str = "open"
    assignee: str | None = None
    priority: str | None = None
    custom_fields: dict[str, Any] = field(default_factory=dict)


class BaseConnector(ABC):
    @abstractmethod
    async def fetch_issue(self, project_id: str, issue_id: str) -> IssueData:
        """課題 1 件を取得して統一ドメインに変換する。"""

    @abstractmethod
    async def fetch_issues(self, project_id: str, **kwargs: Any) -> list[IssueData]:
        """課題一覧を取得する。"""

    @abstractmethod
    async def post_comment(self, project_id: str, issue_id: str, body: str) -> None:
        """課題へコメントを投稿する。"""

    @abstractmethod
    async def update_issue_status(self, project_id: str, issue_id: str, status: str) -> None:
        """課題ステータスを更新する。"""
