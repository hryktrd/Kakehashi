"""ポリシーエンジンの単体テスト。"""
from dataclasses import dataclass, field
from typing import Any

from app.supervisor.policy import PolicyEngine


@dataclass
class FakeIssue:
    id: str = "test-id"
    source_type: str = "backlog"
    source_project_id: str = "PROJ"
    source_issue_id: str = "123"
    title: str = "テスト課題"
    description: str = ""
    comments: list = field(default_factory=list)
    tracker_or_issue_type: str | None = None
    status: str = "open"
    assignee: str | None = None
    priority: str | None = None
    risk_level: str = "low"
    custom_fields: dict[str, Any] = field(default_factory=dict)


def test_low_risk_issue():
    engine = PolicyEngine()
    issue = FakeIssue(title="ボタンの色を変える", description="背景色を青から緑に変更する")
    decision = engine.evaluate(issue)  # type: ignore[arg-type]
    assert decision.allowed is True
    assert decision.risk_level == "low"
    assert decision.requires_approval is False


def test_high_risk_keyword():
    engine = PolicyEngine()
    issue = FakeIssue(title="auth モジュールの修正", description="認証フローのリファクタリング")
    decision = engine.evaluate(issue)  # type: ignore[arg-type]
    assert decision.requires_approval is True
    assert decision.risk_level in ("medium", "high")


def test_db_migration_is_critical():
    engine = PolicyEngine()
    issue = FakeIssue(title="スキーマ変更", description="alter table users add column email varchar(255)")
    decision = engine.evaluate(issue)  # type: ignore[arg-type]
    assert decision.risk_level == "critical"
    assert decision.requires_approval is True


def test_protected_tracker():
    engine = PolicyEngine()
    issue = FakeIssue(title="インフラ変更", tracker_or_issue_type="認証")
    decision = engine.evaluate(issue)  # type: ignore[arg-type]
    assert decision.requires_approval is True
    assert decision.risk_level in ("high", "critical")
