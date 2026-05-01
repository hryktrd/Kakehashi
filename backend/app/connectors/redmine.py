"""Redmine REST API connector。"""
from __future__ import annotations

from typing import Any

import httpx

from app.connectors.base import BaseConnector, IssueData


class RedmineConnector(BaseConnector):
    def __init__(self, url: str, api_key: str) -> None:
        self._base = url.rstrip("/")
        self._headers = {"X-Redmine-API-Key": api_key, "Content-Type": "application/json"}
        self._client = httpx.AsyncClient(timeout=30, headers=self._headers)

    async def fetch_issue(self, project_id: str, issue_id: str) -> IssueData:
        resp = await self._client.get(
            f"{self._base}/issues/{issue_id}.json",
            params={"include": "journals,attachments"},
        )
        resp.raise_for_status()
        raw = resp.json()["issue"]

        comments = [
            {
                "id": j["id"],
                "author": j.get("user", {}).get("name", ""),
                "body": j.get("notes", ""),
                "created_at": j.get("created_on", ""),
            }
            for j in raw.get("journals", [])
            if j.get("notes")
        ]

        return IssueData(
            source_type="redmine",
            source_project_id=project_id,
            source_issue_id=str(raw["id"]),
            title=raw.get("subject", ""),
            description=raw.get("description", "") or "",
            comments=comments,
            tracker_or_issue_type=raw.get("tracker", {}).get("name"),
            status=raw.get("status", {}).get("name", "open"),
            assignee=(raw.get("assigned_to") or {}).get("name"),
            priority=(raw.get("priority") or {}).get("name"),
            custom_fields={
                cf["name"]: cf.get("value")
                for cf in raw.get("custom_fields", [])
                if cf.get("value") is not None
            },
        )

    async def fetch_issues(self, project_id: str, **kwargs: Any) -> list[IssueData]:
        params = {"project_id": project_id, "limit": 100, **kwargs}
        resp = await self._client.get(f"{self._base}/issues.json", params=params)
        resp.raise_for_status()
        results = []
        for raw in resp.json().get("issues", []):
            results.append(
                IssueData(
                    source_type="redmine",
                    source_project_id=project_id,
                    source_issue_id=str(raw["id"]),
                    title=raw.get("subject", ""),
                    description=raw.get("description", "") or "",
                    tracker_or_issue_type=raw.get("tracker", {}).get("name"),
                    status=raw.get("status", {}).get("name", "open"),
                    assignee=(raw.get("assigned_to") or {}).get("name"),
                    priority=(raw.get("priority") or {}).get("name"),
                )
            )
        return results

    async def post_comment(self, project_id: str, issue_id: str, body: str) -> None:
        resp = await self._client.put(
            f"{self._base}/issues/{issue_id}.json",
            json={"issue": {"notes": body}},
        )
        resp.raise_for_status()

    async def update_issue_status(self, project_id: str, issue_id: str, status: str) -> None:
        resp = await self._client.put(
            f"{self._base}/issues/{issue_id}.json",
            json={"issue": {"status_id": status}},
        )
        resp.raise_for_status()

    async def aclose(self) -> None:
        await self._client.aclose()
