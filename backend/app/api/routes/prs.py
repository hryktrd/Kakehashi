from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import audit
from app.core.database import get_db
from app.models.pr import PullRequestRecord
from app.schemas.pr import PRApproveRequest, PullRequestRecordOut

router = APIRouter(prefix="/prs", tags=["pull-requests"])


@router.get("/", response_model=list[PullRequestRecordOut])
async def list_prs(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
) -> list[PullRequestRecord]:
    result = await db.execute(
        select(PullRequestRecord).order_by(PullRequestRecord.created_at.desc()).offset(skip).limit(limit)
    )
    return list(result.scalars().all())


@router.get("/{pr_id}", response_model=PullRequestRecordOut)
async def get_pr(pr_id: str, db: AsyncSession = Depends(get_db)) -> PullRequestRecord:
    result = await db.execute(select(PullRequestRecord).where(PullRequestRecord.id == pr_id))
    pr = result.scalar_one_or_none()
    if not pr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="PR が見つかりません")
    return pr


@router.post("/{pr_id}/approve", response_model=PullRequestRecordOut)
async def approve_pr(
    pr_id: str, body: PRApproveRequest, db: AsyncSession = Depends(get_db)
) -> PullRequestRecord:
    """人間が PR を承認する。merge は別途手動で行う。"""
    result = await db.execute(select(PullRequestRecord).where(PullRequestRecord.id == pr_id))
    pr = result.scalar_one_or_none()
    if not pr:
        raise HTTPException(status_code=404, detail="PR が見つかりません")
    if pr.approved_by:
        raise HTTPException(status_code=400, detail="すでに承認済みです")

    pr.approved_by = body.approver_id
    pr.approved_at = datetime.now(timezone.utc)
    pr.review_state = "approved"

    await audit.record(
        db,
        actor_type="human",
        actor_id=body.approver_id,
        event_type="pr.approved",
        target_type="pull_request_record",
        target_id=pr.id,
        payload={"pr_url": pr.pr_url},
    )
    await db.commit()
    return pr
