#!/usr/bin/env python3
"""Update only the Status column inside README.md's PR_STATUS_TABLE markers."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

START_MARKER = "<!-- PR_STATUS_TABLE:START -->"
END_MARKER = "<!-- PR_STATUS_TABLE:END -->"
ROW_RE = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*\[#\d+\]\(https://github\.com/([^/]+)/([^/]+)/pull/(\d+)\)\s*\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$"
)


def github_request(url: str, token: str | None, payload: dict | None = None) -> dict | list:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "manoj-ck2008-readme-pr-status-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_status_graphql(owner: str, repo: str, number: int, token: str) -> str:
    query = """
    query($owner: String!, $repo: String!, $number: Int!) {
      repository(owner: $owner, name: $repo) {
        pullRequest(number: $number) {
          state
          isDraft
          reviewDecision
        }
      }
    }
    """
    data = github_request(
        "https://api.github.com/graphql",
        token,
        {"query": query, "variables": {"owner": owner, "repo": repo, "number": number}},
    )
    if not isinstance(data, dict) or data.get("errors"):
        raise RuntimeError(f"GraphQL error for {owner}/{repo}#{number}: {data}")
    pr = ((data.get("data") or {}).get("repository") or {}).get("pullRequest")
    if not pr:
        raise RuntimeError(f"PR not found: {owner}/{repo}#{number}")
    if pr["state"] == "MERGED":
        return "Merged"
    if pr["state"] == "CLOSED":
        return "Closed"
    if pr.get("isDraft"):
        return "Draft"
    if pr.get("reviewDecision") == "APPROVED":
        return "Approved"
    return "Open"


def fetch_status_rest(owner: str, repo: str, number: int, token: str | None) -> str:
    pr = github_request(f"https://api.github.com/repos/{owner}/{repo}/pulls/{number}", token)
    if not isinstance(pr, dict):
        raise RuntimeError(f"Unexpected PR response for {owner}/{repo}#{number}")
    if pr.get("merged"):
        return "Merged"
    if pr.get("state") == "closed":
        return "Closed"
    if pr.get("draft"):
        return "Draft"
    reviews = github_request(
        f"https://api.github.com/repos/{owner}/{repo}/pulls/{number}/reviews?per_page=100", token
    )
    latest_by_user: dict[str, str] = {}
    if isinstance(reviews, list):
        for rev in reviews:
            state = rev.get("state")
            login = (rev.get("user") or {}).get("login")
            if login and state in {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}:
                latest_by_user[login] = state
    if any(s == "APPROVED" for s in latest_by_user.values()) and not any(
        s == "CHANGES_REQUESTED" for s in latest_by_user.values()
    ):
        return "Approved"
    return "Open"


def resolve_status(owner: str, repo: str, number: int, token: str | None) -> str:
    if token:
        return fetch_status_graphql(owner, repo, number, token)
    return fetch_status_rest(owner, repo, number, None)


STATUS_ORDER = {"`Merged`": 0, "`Approved`": 1, "`Open`": 2, "`Draft`": 3, "`Closed`": 4}


def update_readme(readme_path: Path, token: str | None, dry_run: bool) -> int:
    text = readme_path.read_text(encoding="utf-8")
    if START_MARKER not in text or END_MARKER not in text:
        print("Error: PR_STATUS_TABLE markers not found in README.md", file=sys.stderr)
        return 1

    before, rest = text.split(START_MARKER, 1)
    block, after = rest.split(END_MARKER, 1)

    changes: list[str] = []
    header_lines: list[str] = []
    pr_rows: list[tuple[int, int, str]] = []
    trailing_lines: list[str] = []
    seen_rows = False
    for idx, line in enumerate(block.splitlines()):
        match = ROW_RE.match(line)
        if not match:
            if seen_rows:
                trailing_lines.append(line)
            else:
                header_lines.append(line)
            continue
        seen_rows = True
        repo_col, owner, repo, num_str, current_status, scope_col = match.groups()
        number = int(num_str)
        new_status = f"`{resolve_status(owner, repo, number, token)}`"
        status_summary = f"{owner}/{repo}#{number}: {current_status} -> {new_status}"
        if current_status != new_status:
            changes.append(status_summary)
            rendered = (
                f"| {repo_col} | [#{number}](https://github.com/{owner}/{repo}/pull/{number}) | {new_status} | {scope_col} |"
            )
        else:
            print(f"OK {owner}/{repo}#{number}: {current_status}")
            rendered = line
        pr_rows.append((STATUS_ORDER.get(new_status, 99), idx, rendered))

    sorted_rows = [row for _, _, row in sorted(pr_rows, key=lambda item: (item[0], item[1]))]
    updated_lines = header_lines + sorted_rows + trailing_lines
    new_block = "\n".join(updated_lines)
    if block.startswith("\n") and not new_block.startswith("\n"):
        new_block = "\n" + new_block
    if block.endswith("\n") and not new_block.endswith("\n"):
        new_block += "\n"

    if new_block == block:
        print("No PR status changes needed.")
        return 0

    for item in changes:
        print(f"UPDATE {item}")
    if not changes:
        print("UPDATE reordered PR table rows by status.")

    if dry_run:
        print("Dry run: README.md not modified.")
        return 0

    updated_text = f"{before}{START_MARKER}{new_block}{END_MARKER}{after}"
    readme_path.write_text(updated_text, encoding="utf-8")
    print(f"Updated {len(changes)} row(s) in {readme_path}.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    token = os.environ.get("GITHUB_TOKEN") or None
    try:
        return update_readme(args.readme, token, args.dry_run)
    except urllib.error.HTTPError as exc:
        print(f"GitHub API HTTP error {exc.code}: {exc.reason}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"Error updating PR statuses: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
