from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import JSON, DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class IssueTask(Base):
    __tablename__ = "issue_tasks"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    source_type: Mapped[str] = mapped_column(String(20))  # backlog | redmine
    source_project_id: Mapped[str] = mapped_column(String(200))
    source_issue_id: Mapped[str] = mapped_column(String(200))
    title: Mapped[str] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    comments: Mapped[list] = mapped_column(JSON, default=list)
    tracker_or_issue_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="open")
    assignee: Mapped[str | None] = mapped_column(String(200), nullable=True)
    priority: Mapped[str | None] = mapped_column(String(50), nullable=True)
    custom_fields: Mapped[dict] = mapped_column(JSON, default=dict)

    # Analysis results
    ai_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    clarification_questions: Mapped[list] = mapped_column(JSON, default=list)
    risk_level: Mapped[str] = mapped_column(String(20), default="low")  # low | medium | high | critical

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    jobs: Mapped[list[ExecutionJob]] = relationship("ExecutionJob", back_populates="issue", lazy="selectin")
