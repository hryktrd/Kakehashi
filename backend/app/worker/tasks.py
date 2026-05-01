"""Celery タスク定義。"""
from __future__ import annotations

import asyncio

from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "kakehashi",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Tokyo",
    enable_utc=True,
    task_soft_time_limit=settings.job_timeout_seconds,
    task_time_limit=settings.job_timeout_seconds + 60,
)


@celery_app.task(bind=True, max_retries=settings.job_max_retries)
def run_job_task(self, job_id: str, repo: str, vcs: str = "github") -> dict:
    """非同期ジョブ実行タスク。"""
    from app.core.database import AsyncSessionLocal
    from app.connectors.github import GitHubConnector
    from app.worker.executor import JobExecutor
    from app.models.job import ExecutionJob
    from app.models.issue import IssueTask
    from sqlalchemy import select

    async def _run() -> dict:
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(ExecutionJob).where(ExecutionJob.id == job_id))
            job = result.scalar_one_or_none()
            if not job:
                return {"error": f"job {job_id} not found"}

            result2 = await db.execute(select(IssueTask).where(IssueTask.id == job.issue_id))
            issue = result2.scalar_one_or_none()
            if not issue:
                return {"error": "issue not found"}

            github = GitHubConnector(settings.github_token) if settings.github_token else None
            executor = JobExecutor(db, github=github)
            await executor.run(job, issue, repo, vcs)
            await db.commit()
            return {"job_id": job_id, "state": job.state}

    try:
        return asyncio.run(_run())
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)
