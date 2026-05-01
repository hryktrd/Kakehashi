"""課題データを統一ドメインモデルへ正規化する。"""
from __future__ import annotations

from app.connectors.base import IssueData
from app.models.issue import IssueTask


class IssueNormalizer:
    def to_model(self, data: IssueData) -> IssueTask:
        return IssueTask(
            source_type=data.source_type,
            source_project_id=data.source_project_id,
            source_issue_id=data.source_issue_id,
            title=data.title,
            description=data.description,
            comments=data.comments,
            tracker_or_issue_type=data.tracker_or_issue_type,
            status=data.status,
            assignee=data.assignee,
            priority=data.priority,
            custom_fields=data.custom_fields,
        )
