"""ポリシーエンジン。課題の実行可否と承認条件を判定する。"""
from __future__ import annotations

from dataclasses import dataclass

from app.models.issue import IssueTask
from app.models.settings import PolicyRule


PROTECTED_TRACKERS = {"認証", "決済", "infrastructure", "db_migration", "security"}
HIGH_RISK_KEYWORDS = {"migration", "auth", "payment", "credential", "secret", "root", "admin"}


@dataclass
class PolicyDecision:
    allowed: bool
    requires_approval: bool
    risk_level: str  # low | medium | high | critical
    reasons: list[str]


class PolicyEngine:
    def __init__(self, rules: list[PolicyRule] | None = None) -> None:
        self._rules = rules or []

    def evaluate(self, issue: IssueTask) -> PolicyDecision:
        reasons: list[str] = []
        risk_level = "low"
        requires_approval = False

        tracker = (issue.tracker_or_issue_type or "").lower()
        combined_text = f"{issue.title} {issue.description or ''}".lower()

        # Tracker-based protection
        if tracker in PROTECTED_TRACKERS:
            risk_level = "high"
            requires_approval = True
            reasons.append(f"保護対象トラッカー: {tracker}")

        # Keyword-based risk detection
        matched_keywords = [kw for kw in HIGH_RISK_KEYWORDS if kw in combined_text]
        if matched_keywords:
            if risk_level == "low":
                risk_level = "medium"
            requires_approval = True
            reasons.append(f"高リスクキーワード検出: {', '.join(matched_keywords)}")

        # DB/migration detection
        if any(w in combined_text for w in ("alter table", "drop table", "drop column", "schema change")):
            risk_level = "critical"
            requires_approval = True
            reasons.append("DB スキーマ変更を含む可能性がある")

        # Custom policy rules
        for rule in self._rules:
            if not rule.is_active:
                continue
            cond = rule.condition
            if "tracker" in cond and cond["tracker"].lower() != tracker:
                continue
            if rule.rule_type == "block":
                return PolicyDecision(
                    allowed=False,
                    requires_approval=False,
                    risk_level="critical",
                    reasons=[f"ポリシールール '{rule.name}' によりブロック"],
                )
            if rule.rule_type == "require_approval":
                requires_approval = True
                reasons.append(f"ポリシールール '{rule.name}' により承認必須")

        return PolicyDecision(
            allowed=True,
            requires_approval=requires_approval,
            risk_level=risk_level,
            reasons=reasons,
        )
