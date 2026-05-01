from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import JSON, Boolean, DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ConnectorSetting(Base):
    """Backlog/Redmine/GitHub/GitLab 連携設定。secrets は暗号化保存。"""

    __tablename__ = "connector_settings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    connector_type: Mapped[str] = mapped_column(String(50))  # backlog | redmine | github | gitlab | slack
    name: Mapped[str] = mapped_column(String(200))
    config: Mapped[dict] = mapped_column(JSON, default=dict)  # non-secret config
    encrypted_secrets: Mapped[str | None] = mapped_column(Text, nullable=True)  # Fernet encrypted JSON
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class PolicyRule(Base):
    """実行ポリシールール。"""

    __tablename__ = "policy_rules"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(200))
    rule_type: Mapped[str] = mapped_column(String(50))  # require_approval | block | allow
    condition: Mapped[dict] = mapped_column(JSON, default=dict)  # e.g. {"tracker": "infra", "risk": "high"}
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
