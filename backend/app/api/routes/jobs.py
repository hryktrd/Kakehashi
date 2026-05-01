from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.job import ExecutionJob
from app.schemas.job import ExecutionJobOut, JobApproveRequest, JobStartRequest
from app.supervisor.orchestrator import Orchestrator
from app.worker.tasks import run_job_task

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/", response_model=list[ExecutionJobOut])
async def list_jobs(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
) -> list[ExecutionJob]:
    result = await db.execute(
        select(ExecutionJob).order_by(ExecutionJob.created_at.desc()).offset(skip).limit(limit)
    )
    return list(result.scalars().all())


@router.get("/{job_id}", response_model=ExecutionJobOut)
async def get_job(job_id: str, db: AsyncSession = Depends(get_db)) -> ExecutionJob:
    result = await db.execute(select(ExecutionJob).where(ExecutionJob.id == job_id))
    job = result.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ジョブが見つかりません")
    return job


@router.post("/{job_id}/approve", response_model=ExecutionJobOut)
async def approve_job(
    job_id: str, body: JobApproveRequest, db: AsyncSession = Depends(get_db)
) -> ExecutionJob:
    result = await db.execute(select(ExecutionJob).where(ExecutionJob.id == job_id))
    job = result.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=404, detail="ジョブが見つかりません")
    if job.state not in ("waiting_clarification", "pending"):
        raise HTTPException(status_code=400, detail=f"承認できない状態: {job.state}")

    orchestrator = Orchestrator(db)
    await orchestrator.approve_job(job, body.approver_id)
    await db.commit()
    return job


@router.post("/{job_id}/start", response_model=ExecutionJobOut)
async def start_job(
    job_id: str, body: JobStartRequest, db: AsyncSession = Depends(get_db)
) -> ExecutionJob:
    """承認済みジョブを Celery キューに投入して実行開始する。"""
    result = await db.execute(select(ExecutionJob).where(ExecutionJob.id == job_id))
    job = result.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=404, detail="ジョブが見つかりません")
    if job.state != "approved":
        raise HTTPException(status_code=400, detail=f"開始できない状態: {job.state}")

    run_job_task.delay(job_id, body.repo, body.vcs)
    return job


@router.post("/{job_id}/cancel", response_model=ExecutionJobOut)
async def cancel_job(
    job_id: str, db: AsyncSession = Depends(get_db)
) -> ExecutionJob:
    result = await db.execute(select(ExecutionJob).where(ExecutionJob.id == job_id))
    job = result.scalar_one_or_none()
    if not job:
        raise HTTPException(status_code=404, detail="ジョブが見つかりません")
    if job.state in ("success", "failed", "cancelled"):
        raise HTTPException(status_code=400, detail=f"既に終了済み: {job.state}")

    orchestrator = Orchestrator(db)
    await orchestrator.cancel_job(job, actor_id="api", reason="手動キャンセル")
    await db.commit()
    return job
