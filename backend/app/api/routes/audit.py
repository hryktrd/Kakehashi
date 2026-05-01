from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.audit import AuditEvent
from app.schemas.audit import AuditEventOut

router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/", response_model=list[AuditEventOut])
async def list_events(
    skip: int = 0,
    limit: int = 100,
    target_type: str | None = None,
    target_id: str | None = None,
    db: AsyncSession = Depends(get_db),
) -> list[AuditEvent]:
    query = select(AuditEvent).order_by(AuditEvent.occurred_at.desc()).offset(skip).limit(limit)
    if target_type:
        query = query.where(AuditEvent.target_type == target_type)
    if target_id:
        query = query.where(AuditEvent.target_id == target_id)
    result = await db.execute(query)
    return list(result.scalars().all())
