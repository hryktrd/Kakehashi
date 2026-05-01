"""ジョブ実行エンジン。branch 作成 → コード生成 → commit → PR 作成までを担う。"""
from __future__ import annotations

import re
from datetime import datetime, timezone

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from app.connectors.github import GitHubConnector
from app.connectors.gitlab import GitLabConnector
from app.core import audit
from app.models.job import ExecutionJob
from app.models.issue import IssueTask
from app.models.pr import PullRequestRecord
from app.supervisor.model_gateway import ModelGateway
from app.worker.code_generator import CodeGenerator, ReviewFixer

logger = structlog.get_logger()


def _slugify(text: str, max_len: int = 50) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower())
    slug = re.sub(r"[\s_-]+", "-", slug).strip("-")
    return slug[:max_len]


class JobExecutor:
    def __init__(
        self,
        db: AsyncSession,
        *,
        github: GitHubConnector | None = None,
        gitlab: GitLabConnector | None = None,
        gateway: ModelGateway | None = None,
    ) -> None:
        self._db = db
        self._github = github
        self._gitlab = gitlab
        self._gateway = gateway or ModelGateway()
        self._generator = CodeGenerator(self._gateway)
        self._fixer = ReviewFixer(self._gateway)

    async def run(self, job: ExecutionJob, issue: IssueTask, repo: str, vcs: str = "github") -> None:
        """承認済みジョブを実行する。"""
        job.state = "running"
        job.started_at = datetime.now(timezone.utc)
        job.repo_full_name = repo
        await self._db.flush()

        await audit.record(
            self._db,
            actor_type="agent",
            actor_id="worker",
            event_type="job.started",
            target_type="execution_job",
            target_id=job.id,
            payload={"repo": repo, "vcs": vcs},
        )

        try:
            branch_name = f"kakehashi/{issue.source_issue_id}-{_slugify(issue.title)}"
            job.branch_name = branch_name

            # Branch creation
            if vcs == "github" and self._github:
                sha = await self._github.get_default_branch_sha(repo)
                await self._github.create_branch(repo, branch_name, sha)
            elif vcs == "gitlab" and self._gitlab:
                sha = await self._gitlab.get_default_branch_sha(repo)
                await self._gitlab.create_branch(repo, branch_name, sha)

            await audit.record(
                self._db,
                actor_type="agent",
                actor_id="worker",
                event_type="branch.created",
                target_type="execution_job",
                target_id=job.id,
                payload={"branch": branch_name},
            )

            # Code generation (requires LLM)
            generated = await self._generator.generate(issue, job)
            files = generated.get("files", [])
            commit_message = generated.get("commit_message", f"feat: {issue.title}")
            pr_title = generated.get("pr_title", issue.title)
            pr_body = generated.get("pr_body", "")

            # Commit files
            if files:
                if vcs == "github" and self._github:
                    await self._github.create_commit(
                        repo,
                        branch=branch_name,
                        message=commit_message,
                        changes=files,
                    )

            # Create draft PR
            pr_record = PullRequestRecord(job_id=job.id, repo=repo, vcs_type=vcs)
            if vcs == "github" and self._github:
                pr_data = await self._github.create_pull_request(
                    repo,
                    title=pr_title,
                    body=pr_body,
                    head=branch_name,
                    base="main",
                    draft=True,
                )
                pr_record.pr_number = pr_data["number"]
                pr_record.pr_url = pr_data["html_url"]
                pr_record.state = "draft"
            elif vcs == "gitlab" and self._gitlab:
                mr_data = await self._gitlab.create_pull_request(
                    repo,
                    title=pr_title,
                    body=pr_body,
                    head=branch_name,
                    base="main",
                    draft=True,
                )
                pr_record.pr_number = mr_data.get("iid")
                pr_record.pr_url = mr_data.get("web_url")
                pr_record.state = "draft"

            self._db.add(pr_record)
            await self._db.flush()

            await audit.record(
                self._db,
                actor_type="agent",
                actor_id="worker",
                event_type="pr.created",
                target_type="pull_request_record",
                target_id=pr_record.id,
                payload={"pr_url": pr_record.pr_url, "pr_number": pr_record.pr_number},
            )

            job.state = "success"
            job.finished_at = datetime.now(timezone.utc)
            await self._db.flush()

            logger.info("job.success", job_id=job.id, pr_url=pr_record.pr_url)

        except Exception as exc:
            job.state = "failed"
            job.failure_reason = str(exc)
            job.finished_at = datetime.now(timezone.utc)
            await self._db.flush()
            await audit.record(
                self._db,
                actor_type="agent",
                actor_id="worker",
                event_type="job.failed",
                target_type="execution_job",
                target_id=job.id,
                payload={"error": str(exc)},
            )
            logger.error("job.failed", job_id=job.id, error=str(exc))
            raise

    async def handle_review(
        self, job: ExecutionJob, issue: IssueTask, pr: PullRequestRecord
    ) -> None:
        """レビュー指摘を取得して再修正コミットを行う。"""
        if job.vcs_type if hasattr(job, "vcs_type") else pr.vcs_type == "github" and self._github:
            comments = await self._github.list_review_comments(pr.repo, pr.pr_number)
            issue_comments = await self._github.list_issue_comments(pr.repo, pr.pr_number)
            all_comments = [
                {"body": c.get("body", ""), "path": c.get("path", ""), "line": c.get("line")}
                for c in comments + issue_comments
            ]
        else:
            all_comments = []

        if not all_comments:
            return

        fixed = await self._fixer.fix(issue, job, all_comments, [])
        fixed_files = fixed.get("files", [])
        commit_msg = fixed.get("commit_message", "fix: レビュー指摘対応")

        if fixed_files and self._github:
            await self._github.create_commit(
                pr.repo,
                branch=job.branch_name,
                message=commit_msg,
                changes=fixed_files,
            )

        await audit.record(
            self._db,
            actor_type="agent",
            actor_id="worker",
            event_type="review.fixed",
            target_type="pull_request_record",
            target_id=pr.id,
            payload={"commit_message": commit_msg, "files_changed": len(fixed_files)},
        )
