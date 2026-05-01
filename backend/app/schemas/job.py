from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ExecutionJobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    issue_id: str
    state: str
    risk_level: str
    plan_summary: str | None
    selected_model: str | None
    branch_name: str | None
    repo_full_name: str | None
    failure_reason: str | None
    started_at: datetime | None
    finished_at: datetime | None
    created_at: datetime
    updated_at: datetime


class JobApproveRequest(BaseModel):
    approver_id: str


class JobStartRequest(BaseModel):
    repo: str
    vcs: str = "github"
