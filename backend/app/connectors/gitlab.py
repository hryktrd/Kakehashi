"""GitLab REST API connector。"""
from __future__ import annotations

from typing import Any
from urllib.parse import quote

import httpx


class GitLabConnector:
    def __init__(self, url: str, token: str) -> None:
        self._client = httpx.AsyncClient(
            base_url=f"{url.rstrip('/')}/api/v4",
            headers={"PRIVATE-TOKEN": token},
            timeout=30,
        )

    def _encode(self, repo: str) -> str:
        return quote(repo, safe="")

    async def get_default_branch_sha(self, repo: str) -> str:
        resp = await self._client.get(f"/projects/{self._encode(repo)}")
        resp.raise_for_status()
        default = resp.json()["default_branch"]
        branch_resp = await self._client.get(
            f"/projects/{self._encode(repo)}/repository/branches/{default}"
        )
        branch_resp.raise_for_status()
        return branch_resp.json()["commit"]["id"]

    async def create_branch(self, repo: str, branch: str, ref: str) -> dict[str, Any]:
        resp = await self._client.post(
            f"/projects/{self._encode(repo)}/repository/branches",
            json={"branch": branch, "ref": ref},
        )
        resp.raise_for_status()
        return resp.json()

    async def create_pull_request(
        self,
        repo: str,
        *,
        title: str,
        body: str,
        head: str,
        base: str,
        draft: bool = True,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "title": f"Draft: {title}" if draft else title,
            "description": body,
            "source_branch": head,
            "target_branch": base,
        }
        resp = await self._client.post(
            f"/projects/{self._encode(repo)}/merge_requests", json=payload
        )
        resp.raise_for_status()
        return resp.json()

    async def aclose(self) -> None:
        await self._client.aclose()
