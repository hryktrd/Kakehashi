"""ModelRouter の単体テスト。"""
from dataclasses import dataclass, field


@dataclass
class FakeIssue:
    id: str = "test-id"
    source_type: str = "backlog"
    source_project_id: str = "PROJ"
    source_issue_id: str = "1"
    title: str = "テスト"
    description: str = ""
    comments: list = field(default_factory=list)
    risk_level: str = "low"


def test_planner_task_returns_planner_model():
    from app.supervisor.model_router import ModelRouter
    router = ModelRouter()
    issue = FakeIssue()
    model = router.select_model(issue, task_type="plan")  # type: ignore[arg-type]
    assert len(model) > 0


def test_high_risk_uses_fallback():
    from app.supervisor.model_router import ModelRouter
    from app.core.config import settings
    router = ModelRouter()
    issue = FakeIssue(risk_level="high")
    model = router.select_model(issue, task_type="code")  # type: ignore[arg-type]
    assert model == settings.model_fallback


def test_low_risk_short_uses_coder():
    from app.supervisor.model_router import ModelRouter
    from app.core.config import settings
    router = ModelRouter()
    issue = FakeIssue(risk_level="low", description="短い説明")
    model = router.select_model(issue, task_type="code")  # type: ignore[arg-type]
    assert model == settings.model_coder
