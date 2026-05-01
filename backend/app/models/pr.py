from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class PullRequestRecord(Base):
    __tablename__ = "pull_request_records"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    job_id: Mapped[str] = mapped_column(String(36), ForeignKey("execution_jobs.id"), nullable=False)
    repo: Mapped[str] = mapped_column(String(300))
    pr_number: Mapped[int | None] = mapped_column(Integer, nullable=True)
    pr_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    vcs_type: Mapped[str] = mapped_column(String(20), default="github")  # github | gitlab

    state: Mapped[str] = mapped_column(String(30), default="draft")  # draft | open | merged | closed
    review_state: Mapped[str] = mapped_column(String(30), default="pending")
    ci_state: Mapped[str] = mapped_column(String(30), default="pending")
    merge_conflict: Mapped[bool] = mapped_column(default=False)
    approved_by: Mapped[str | None] = mapped_column(String(200), nullable=True)
    approved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    job: Mapped[ExecutionJob] = relationship("ExecutionJob", back_populates="pull_requests")
