"""監査ログ書き込みユーティリティ。"""
from __future__ import annotations

from typing import Any

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.audit import AuditEvent

logger = structlog.get_logger()


async def record(
    db: AsyncSession,
    *,
    actor_type: str,
    actor_id: str,
    event_type: str,
    target_type: str,
    target_id: str,
    payload: dict[str, Any] | None = None,
) -> AuditEvent:
    event = AuditEvent(
        actor_type=actor_type,
        actor_id=actor_id,
        event_type=event_type,
        target_type=target_type,
        target_id=target_id,
        payload=payload or {},
    )
    db.add(event)
    await db.flush()
    logger.info(
        "audit",
        actor_type=actor_type,
        actor_id=actor_id,
        event_type=event_type,
        target_type=target_type,
        target_id=target_id,
    )
    return event
