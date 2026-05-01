from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import JSON, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class ExecutionJob(Base):
    __tablename__ = "execution_jobs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    issue_id: Mapped[str] = mapped_column(String(36), ForeignKey("issue_tasks.id"), nullable=False)

    state: Mapped[str] = mapped_column(
        String(30), default="pending"
    )  # pending | analyzing | waiting_clarification | approved | running | success | failed | cancelled
    risk_level: Mapped[str] = mapped_column(String(20), default="low")
    plan_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    selected_model: Mapped[str | None] = mapped_column(String(100), nullable=True)
    branch_name: Mapped[str | None] = mapped_column(String(300), nullable=True)
    repo_full_name: Mapped[str | None] = mapped_column(String(300), nullable=True)

    execution_log: Mapped[str | None] = mapped_column(Text, nullable=True)
    failure_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    extra: Mapped[dict] = mapped_column(JSON, default=dict)

    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    issue: Mapped[IssueTask] = relationship("IssueTask", back_populates="jobs")
    pull_requests: Mapped[list[PullRequestRecord]] = relationship(
        "PullRequestRecord", back_populates="job", lazy="selectin"
    )
