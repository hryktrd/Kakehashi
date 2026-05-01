"""GitHub REST API connector。"""
from __future__ import annotations

from typing import Any

import httpx


class GitHubConnector:
    def __init__(self, token: str) -> None:
        self._client = httpx.AsyncClient(
            base_url="https://api.github.com",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            timeout=30,
        )

    async def create_branch(self, repo: str, branch: str, base_sha: str) -> dict[str, Any]:
        resp = await self._client.post(
            f"/repos/{repo}/git/refs",
            json={"ref": f"refs/heads/{branch}", "sha": base_sha},
        )
        resp.raise_for_status()
        return resp.json()

    async def get_default_branch_sha(self, repo: str) -> str:
        resp = await self._client.get(f"/repos/{repo}")
        resp.raise_for_status()
        default = resp.json()["default_branch"]
        ref_resp = await self._client.get(f"/repos/{repo}/git/ref/heads/{default}")
        ref_resp.raise_for_status()
        return ref_resp.json()["object"]["sha"]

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
        resp = await self._client.post(
            f"/repos/{repo}/pulls",
            json={"title": title, "body": body, "head": head, "base": base, "draft": draft},
        )
        resp.raise_for_status()
        return resp.json()

    async def get_pull_request(self, repo: str, pr_number: int) -> dict[str, Any]:
        resp = await self._client.get(f"/repos/{repo}/pulls/{pr_number}")
        resp.raise_for_status()
        return resp.json()

    async def list_review_comments(self, repo: str, pr_number: int) -> list[dict[str, Any]]:
        resp = await self._client.get(f"/repos/{repo}/pulls/{pr_number}/comments")
        resp.raise_for_status()
        return resp.json()

    async def list_issue_comments(self, repo: str, pr_number: int) -> list[dict[str, Any]]:
        resp = await self._client.get(f"/repos/{repo}/issues/{pr_number}/comments")
        resp.raise_for_status()
        return resp.json()

    async def create_commit(
        self, repo: str, *, branch: str, message: str, changes: list[dict[str, Any]]
    ) -> dict[str, Any]:
        """changes: [{"path": "...", "content": "..."}, ...]"""
        # Get latest commit SHA for branch
        ref_resp = await self._client.get(f"/repos/{repo}/git/ref/heads/{branch}")
        ref_resp.raise_for_status()
        parent_sha = ref_resp.json()["object"]["sha"]

        # Get base tree SHA
        commit_resp = await self._client.get(f"/repos/{repo}/git/commits/{parent_sha}")
        commit_resp.raise_for_status()
        base_tree_sha = commit_resp.json()["tree"]["sha"]

        # Create blobs and build tree
        tree_items = []
        for change in changes:
            blob_resp = await self._client.post(
                f"/repos/{repo}/git/blobs",
                json={"content": change["content"], "encoding": "utf-8"},
            )
            blob_resp.raise_for_status()
            tree_items.append(
                {"path": change["path"], "mode": "100644", "type": "blob", "sha": blob_resp.json()["sha"]}
            )

        tree_resp = await self._client.post(
            f"/repos/{repo}/git/trees",
            json={"base_tree": base_tree_sha, "tree": tree_items},
        )
        tree_resp.raise_for_status()
        tree_sha = tree_resp.json()["sha"]

        # Create commit
        new_commit_resp = await self._client.post(
            f"/repos/{repo}/git/commits",
            json={"message": message, "tree": tree_sha, "parents": [parent_sha]},
        )
        new_commit_resp.raise_for_status()
        new_sha = new_commit_resp.json()["sha"]

        # Update branch ref
        await self._client.patch(
            f"/repos/{repo}/git/refs/heads/{branch}",
            json={"sha": new_sha},
        )
        return new_commit_resp.json()

    async def aclose(self) -> None:
        await self._client.aclose()
