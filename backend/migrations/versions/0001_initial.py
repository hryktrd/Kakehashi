"""initial schema

Revision ID: 0001
Revises:
Create Date: 2026-05-01
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "0001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "issue_tasks",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("source_type", sa.String(20), nullable=False),
        sa.Column("source_project_id", sa.String(200), nullable=False),
        sa.Column("source_issue_id", sa.String(200), nullable=False),
        sa.Column("title", sa.Text, nullable=False),
        sa.Column("description", sa.Text),
        sa.Column("comments", sa.JSON, nullable=False, server_default="[]"),
        sa.Column("tracker_or_issue_type", sa.String(100)),
        sa.Column("status", sa.String(50), nullable=False, server_default="open"),
        sa.Column("assignee", sa.String(200)),
        sa.Column("priority", sa.String(50)),
        sa.Column("custom_fields", sa.JSON, nullable=False, server_default="{}"),
        sa.Column("ai_summary", sa.Text),
        sa.Column("clarification_questions", sa.JSON, nullable=False, server_default="[]"),
        sa.Column("risk_level", sa.String(20), nullable=False, server_default="low"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_issue_tasks_source", "issue_tasks", ["source_type", "source_project_id", "source_issue_id"])

    op.create_table(
        "execution_jobs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("issue_id", sa.String(36), sa.ForeignKey("issue_tasks.id"), nullable=False),
        sa.Column("state", sa.String(30), nullable=False, server_default="pending"),
        sa.Column("risk_level", sa.String(20), nullable=False, server_default="low"),
        sa.Column("plan_summary", sa.Text),
        sa.Column("selected_model", sa.String(100)),
        sa.Column("branch_name", sa.String(300)),
        sa.Column("repo_full_name", sa.String(300)),
        sa.Column("execution_log", sa.Text),
        sa.Column("failure_reason", sa.Text),
        sa.Column("extra", sa.JSON, nullable=False, server_default="{}"),
        sa.Column("started_at", sa.DateTime(timezone=True)),
        sa.Column("finished_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_execution_jobs_issue_id", "execution_jobs", ["issue_id"])
    op.create_index("ix_execution_jobs_state", "execution_jobs", ["state"])

    op.create_table(
        "pull_request_records",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("job_id", sa.String(36), sa.ForeignKey("execution_jobs.id"), nullable=False),
        sa.Column("repo", sa.String(300), nullable=False),
        sa.Column("pr_number", sa.Integer),
        sa.Column("pr_url", sa.Text),
        sa.Column("vcs_type", sa.String(20), nullable=False, server_default="github"),
        sa.Column("state", sa.String(30), nullable=False, server_default="draft"),
        sa.Column("review_state", sa.String(30), nullable=False, server_default="pending"),
        sa.Column("ci_state", sa.String(30), nullable=False, server_default="pending"),
        sa.Column("merge_conflict", sa.Boolean, nullable=False, server_default="false"),
        sa.Column("approved_by", sa.String(200)),
        sa.Column("approved_at", sa.DateTime(timezone=True)),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "audit_events",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("actor_type", sa.String(20), nullable=False),
        sa.Column("actor_id", sa.String(200), nullable=False),
        sa.Column("event_type", sa.String(100), nullable=False),
        sa.Column("target_type", sa.String(100), nullable=False),
        sa.Column("target_id", sa.String(200), nullable=False),
        sa.Column("payload", sa.JSON, nullable=False, server_default="{}"),
        sa.Column("occurred_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )
    op.create_index("ix_audit_events_target", "audit_events", ["target_type", "target_id"])
    op.create_index("ix_audit_events_occurred_at", "audit_events", ["occurred_at"])

    op.create_table(
        "connector_settings",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("connector_type", sa.String(50), nullable=False),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("config", sa.JSON, nullable=False, server_default="{}"),
        sa.Column("encrypted_secrets", sa.Text),
        sa.Column("is_active", sa.Boolean, nullable=False, server_default="true"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "policy_rules",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(200), nullable=False),
        sa.Column("rule_type", sa.String(50), nullable=False),
        sa.Column("condition", sa.JSON, nullable=False, server_default="{}"),
        sa.Column("is_active", sa.Boolean, nullable=False, server_default="true"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("policy_rules")
    op.drop_table("connector_settings")
    op.drop_table("audit_events")
    op.drop_table("pull_request_records")
    op.drop_table("execution_jobs")
    op.drop_table("issue_tasks")
