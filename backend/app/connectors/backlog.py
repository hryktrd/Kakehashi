"""Backlog API v2 connector。"""
from __future__ import annotations

from typing import Any

import httpx

from app.connectors.base import BaseConnector, IssueData


class BacklogConnector(BaseConnector):
    def __init__(self, space: str, api_key: str) -> None:
        self._base = f"https://{space}.backlog.com/api/v2"
        self._key = api_key
        self._client = httpx.AsyncClient(timeout=30)

    def _params(self, **extra: Any) -> dict[str, Any]:
        return {"apiKey": self._key, **extra}

    async def fetch_issue(self, project_id: str, issue_id: str) -> IssueData:
        resp = await self._client.get(
            f"{self._base}/issues/{issue_id}", params=self._params()
        )
        resp.raise_for_status()
        raw = resp.json()

        comments = await self._fetch_comments(issue_id)

        return IssueData(
            source_type="backlog",
            source_project_id=project_id,
            source_issue_id=str(raw["id"]),
            title=raw.get("summary", ""),
            description=raw.get("description", "") or "",
            comments=comments,
            tracker_or_issue_type=raw.get("issueType", {}).get("name"),
            status=raw.get("status", {}).get("name", "open"),
            assignee=(raw.get("assignee") or {}).get("name"),
            priority=(raw.get("priority") or {}).get("name"),
            custom_fields={
                cf["name"]: cf.get("value")
                for cf in raw.get("customFields", [])
                if cf.get("value") is not None
            },
        )

    async def fetch_issues(self, project_id: str, **kwargs: Any) -> list[IssueData]:
        params = self._params(projectId=[project_id], **kwargs)
        resp = await self._client.get(f"{self._base}/issues", params=params)
        resp.raise_for_status()
        results = []
        for raw in resp.json():
            results.append(
                IssueData(
                    source_type="backlog",
                    source_project_id=project_id,
                    source_issue_id=str(raw["id"]),
                    title=raw.get("summary", ""),
                    description=raw.get("description", "") or "",
                    tracker_or_issue_type=raw.get("issueType", {}).get("name"),
                    status=raw.get("status", {}).get("name", "open"),
                    assignee=(raw.get("assignee") or {}).get("name"),
                    priority=(raw.get("priority") or {}).get("name"),
                )
            )
        return results

    async def _fetch_comments(self, issue_id: str) -> list[dict[str, Any]]:
        resp = await self._client.get(
            f"{self._base}/issues/{issue_id}/comments", params=self._params()
        )
        if resp.status_code != 200:
            return []
        return [
            {
                "id": c["id"],
                "author": (c.get("createdUser") or {}).get("name", ""),
                "body": c.get("content", ""),
                "created_at": c.get("created", ""),
            }
            for c in resp.json()
        ]

    async def post_comment(self, project_id: str, issue_id: str, body: str) -> None:
        resp = await self._client.post(
            f"{self._base}/issues/{issue_id}/comments",
            params=self._params(),
            data={"content": body},
        )
        resp.raise_for_status()

    async def update_issue_status(self, project_id: str, issue_id: str, status: str) -> None:
        # Backlog では status は ID で指定する必要があるため、別途マッピングが必要
        pass

    async def aclose(self) -> None:
        await self._client.aclose()
