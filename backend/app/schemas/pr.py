from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PullRequestRecordOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    job_id: str
    repo: str
    pr_number: int | None
    pr_url: str | None
    vcs_type: str
    state: str
    review_state: str
    ci_state: str
    merge_conflict: bool
    approved_by: str | None
    approved_at: datetime | None
    created_at: datetime
    updated_at: datetime


class PRApproveRequest(BaseModel):
    approver_id: str
