from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.connectors.backlog import BacklogConnector
from app.connectors.redmine import RedmineConnector
from app.core.config import settings
from app.core.database import get_db
from app.models.issue import IssueTask
from app.schemas.issue import IssueIngestRequest, IssueTaskOut
from app.supervisor.orchestrator import Orchestrator
from app.supervisor.policy import PolicyEngine

router = APIRouter(prefix="/issues", tags=["issues"])


@router.get("/", response_model=list[IssueTaskOut])
async def list_issues(
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
) -> list[IssueTask]:
    result = await db.execute(
        select(IssueTask).order_by(IssueTask.created_at.desc()).offset(skip).limit(limit)
    )
    return list(result.scalars().all())


@router.get("/{issue_id}", response_model=IssueTaskOut)
async def get_issue(issue_id: str, db: AsyncSession = Depends(get_db)) -> IssueTask:
    result = await db.execute(select(IssueTask).where(IssueTask.id == issue_id))
    issue = result.scalar_one_or_none()
    if not issue:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="課題が見つかりません")
    return issue


@router.post("/ingest", status_code=status.HTTP_201_CREATED)
async def ingest_issue(body: IssueIngestRequest, db: AsyncSession = Depends(get_db)) -> dict:
    """Backlog / Redmine から課題を取り込み、ジョブを作成する。"""
    if body.source_type == "backlog":
        connector = BacklogConnector(settings.backlog_space, settings.backlog_api_key)
    elif body.source_type == "redmine":
        connector = RedmineConnector(settings.redmine_url, settings.redmine_api_key)
    else:
        raise HTTPException(status_code=400, detail=f"未対応の source_type: {body.source_type}")

    try:
        issue_data = await connector.fetch_issue(body.project_id, body.issue_id)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"外部連携エラー: {exc}")
    finally:
        await connector.aclose()

    orchestrator = Orchestrator(db)
    job = await orchestrator.ingest_issue(issue_data, actor_id="api")
    await db.commit()

    return {
        "issue_id": job.issue_id,
        "job_id": job.id,
        "state": job.state,
        "risk_level": job.risk_level,
    }
