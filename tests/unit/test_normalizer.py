"""IssueNormalizer の単体テスト。"""
from app.connectors.base import IssueData
from app.supervisor.normalizer import IssueNormalizer


def test_normalizer_maps_all_fields():
    data = IssueData(
        source_type="backlog",
        source_project_id="PROJ",
        source_issue_id="42",
        title="テストタイトル",
        description="テスト説明",
        comments=[{"author": "alice", "body": "ok"}],
        tracker_or_issue_type="バグ",
        status="open",
        assignee="Bob",
        priority="高",
        custom_fields={"sprint": "S1"},
    )
    normalizer = IssueNormalizer()
    issue = normalizer.to_model(data)

    assert issue.source_type == "backlog"
    assert issue.source_issue_id == "42"
    assert issue.title == "テストタイトル"
    assert issue.comments == [{"author": "alice", "body": "ok"}]
    assert issue.custom_fields == {"sprint": "S1"}
