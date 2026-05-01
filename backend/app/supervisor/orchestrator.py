"""Supervisor オーケストレーター。課題取り込みからジョブ起動までの制御フロー。"""
from __future__ import annotations

from datetime import datetime, timezone

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.connectors.base import IssueData
from app.core import audit
from app.models.job import ExecutionJob
from app.supervisor.analyzer import IssueAnalyzer
from app.supervisor.model_gateway import ModelGateway
from app.supervisor.model_router import ModelRouter
from app.supervisor.normalizer import IssueNormalizer
from app.supervisor.policy import PolicyEngine

logger = structlog.get_logger()


class Orchestrator:
    def __init__(
        self,
        db: AsyncSession,
        policy_engine: PolicyEngine | None = None,
        gateway: ModelGateway | None = None,
    ) -> None:
        self._db = db
        self._policy = policy_engine or PolicyEngine()
        self._normalizer = IssueNormalizer()
        self._router = ModelRouter()
        self._gateway = gateway or ModelGateway()
        self._analyzer = IssueAnalyzer(self._gateway, self._router)

    async def ingest_issue(self, data: IssueData, actor_id: str = "system") -> ExecutionJob:
        """課題を取り込み、分析してジョブを作成する。"""
        issue = self._normalizer.to_model(data)
        self._db.add(issue)
        await self._db.flush()

        await audit.record(
            self._db,
            actor_type="system",
            actor_id=actor_id,
            event_type="issue.ingested",
            target_type="issue_task",
            target_id=issue.id,
            payload={"title": issue.title, "source": data.source_type},
        )

        # Policy check
        decision = self._policy.evaluate(issue)
        issue.risk_level = decision.risk_level

        if not decision.allowed:
            job = ExecutionJob(
                issue_id=issue.id,
                state="cancelled",
                risk_level=decision.risk_level,
                failure_reason="; ".join(decision.reasons),
            )
            self._db.add(job)
            await self._db.flush()
            await audit.record(
                self._db,
                actor_type="system",
                actor_id="policy_engine",
                event_type="job.blocked",
                target_type="execution_job",
                target_id=job.id,
                payload={"reasons": decision.reasons},
            )
            return job

        # LLM analysis (skipped when gateway is unavailable)
        initial_state = "waiting_clarification" if decision.requires_approval else "approved"
        try:
            analysis = await self._analyzer.analyze(issue)
            issue.ai_summary = analysis.get("summary")
            issue.clarification_questions = analysis.get("clarification_questions", [])
            plan_summary = analysis.get("implementation_hint", "")
            if issue.clarification_questions:
                initial_state = "waiting_clarification"
        except Exception as exc:
            logger.warning("llm_analysis_failed", error=str(exc))
            plan_summary = ""
            issue.ai_summary = None

        selected_model = self._router.select_model(issue, task_type="code")

        job = ExecutionJob(
            issue_id=issue.id,
            state=initial_state,
            risk_level=decision.risk_level,
            plan_summary=plan_summary,
            selected_model=selected_model,
        )
        self._db.add(job)
        await self._db.flush()

        await audit.record(
            self._db,
            actor_type="system",
            actor_id="orchestrator",
            event_type="job.created",
            target_type="execution_job",
            target_id=job.id,
            payload={"state": initial_state, "risk_level": decision.risk_level, "model": selected_model},
        )

        logger.info("job.created", job_id=job.id, state=initial_state)
        return job

    async def approve_job(self, job: ExecutionJob, approver_id: str) -> None:
        """人間承認後にジョブを実行可能状態へ遷移する。"""
        job.state = "approved"
        await audit.record(
            self._db,
            actor_type="human",
            actor_id=approver_id,
            event_type="job.approved",
            target_type="execution_job",
            target_id=job.id,
        )
        await self._db.flush()

    async def cancel_job(self, job: ExecutionJob, actor_id: str, reason: str = "") -> None:
        job.state = "cancelled"
        job.failure_reason = reason
        job.finished_at = datetime.now(timezone.utc)
        await audit.record(
            self._db,
            actor_type="human",
            actor_id=actor_id,
            event_type="job.cancelled",
            target_type="execution_job",
            target_id=job.id,
            payload={"reason": reason},
        )
        await self._db.flush()
