from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class IssueIngestRequest(BaseModel):
    source_type: str  # backlog | redmine
    project_id: str
    issue_id: str
    repo: str
    vcs: str = "github"


class IssueTaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    source_type: str
    source_project_id: str
    source_issue_id: str
    title: str
    description: str | None
    tracker_or_issue_type: str | None
    status: str
    assignee: str | None
    priority: str | None
    risk_level: str
    ai_summary: str | None
    clarification_questions: list[Any]
    created_at: datetime
    updated_at: datetime
