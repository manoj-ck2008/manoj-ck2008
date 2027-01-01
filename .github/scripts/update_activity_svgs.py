#!/usr/bin/env python3
"""Generate dark and light GitHub activity snapshot SVGs from live GraphQL data."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

GRAPHQL_QUERY = """
query($login: String!, $prQuery: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
  search(query: $prQuery, type: ISSUE, first: 50) {
    nodes {
      ... on PullRequest {
        number
        state
        isDraft
        reviewDecision
        updatedAt
        repository {
          name
          nameWithOwner
          primaryLanguage {
            name
            color
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "border": "#30363D",
        "text": "#F0F6FC",
        "body": "#C9D1D9",
        "muted": "#8B949E",
        "dim": "#6E7681",
        "merged": "#A371F7",
        "approved": "#3FB950",
        "open": "#58A6FF",
        "bars": ["#21262D", "#0E4429", "#006D32", "#26A641", "#39D353"],
        "fallback_lang": "#8B949E",
    },
    "light": {
        "bg": "#FFFFFF",
        "border": "#D0D7DE",
        "text": "#1F2328",
        "body": "#24292F",
        "muted": "#475569",
        "dim": "#64748B",
        "merged": "#8250DF",
        "approved": "#1A7F37",
        "open": "#0969DA",
        "bars": ["#EBEDF0", "#9BE9A8", "#40C463", "#30A14E", "#216E39"],
        "fallback_lang": "#64748B",
    },
}


def graphql_request(token: str, variables: dict) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "manoj-ck2008-activity-svg-updater",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not isinstance(data, dict) or data.get("errors"):
        raise RuntimeError(f"GraphQL error: {data}")
    return data["data"]


def bar_level(count: int, max_count: int) -> int:
    if count <= 0:
        return 0
    if max_count <= 4:
        return min(4, count)
    ratio = math.log1p(count) / math.log1p(max_count)
    if ratio < 0.35:
        return 1
    if ratio < 0.58:
        return 2
    if ratio < 0.80:
        return 3
    return 4


def fmt_short_date(iso_date: str) -> str:
    d = dt.date.fromisoformat(iso_date)
    return f"{d.strftime('%b')} {d.day}"


def fmt_month_year(iso_date: str) -> str:
    d = dt.date.fromisoformat(iso_date)
    return d.strftime("%b %Y").upper()


def shorten_repo_name(name: str, limit: int = 22) -> str:
    short = name.replace("opentelemetry-", "otel-") if len(name) > limit else name
    if len(short) > limit:
        return short[: limit - 3] + "..."
    return short


def classify_pr(pr: dict) -> str:
    state = pr.get("state")
    if state == "MERGED":
        return "merged"
    if state == "CLOSED":
        return "closed"
    if pr.get("isDraft"):
        return "open"
    if pr.get("reviewDecision") == "APPROVED":
        return "approved"
    return "open"


def build_segments(counts: list[tuple[str, int]], x_start: int, total_w: int, gap: int = 3) -> list[tuple[str, float, float]]:
    active = [(key, cnt) for key, cnt in counts if cnt > 0]
    if not active:
        return []
    total_cnt = sum(cnt for _, cnt in active)
    avail_w = total_w - gap * (len(active) - 1)
    min_w = 18.0
    raw = [(key, max(min_w, avail_w * (cnt / total_cnt))) for key, cnt in active]
    scale = avail_w / sum(w for _, w in raw)
    x = float(x_start)
    out = []
    for i, (key, w) in enumerate(raw):
        seg_w = (x_start + total_w - x) if i == len(raw) - 1 else round(w * scale, 1)
        out.append((key, round(x, 1), round(seg_w, 1)))
        x += seg_w + gap
    return out


def summarize_active_repos(prs: list[dict], limit: int = 3) -> list[dict]:
    by_repo: dict[str, dict] = {}
    for pr in prs:
        if not pr or not pr.get("repository"):
            continue
        status = classify_pr(pr)
        if status == "closed":
            continue
        repo = pr["repository"]
        nwo = repo["nameWithOwner"]
        entry = by_repo.setdefault(
            nwo,
            {
                "name": repo["name"],
                "lang_color": (repo.get("primaryLanguage") or {}).get("color"),
                "latest": pr.get("updatedAt") or "",
                "prs": [],
            },
        )
        if (pr.get("updatedAt") or "") > entry["latest"]:
            entry["latest"] = pr.get("updatedAt") or ""
        entry["prs"].append((pr["number"], status))

    ranked = sorted(by_repo.values(), key=lambda r: r["latest"], reverse=True)[:limit]
    rows = []
    for item in ranked:
        pr_items = sorted(item["prs"], key=lambda p: p[0], reverse=True)
        merged_nums = [n for n, s in pr_items if s == "merged"]
        approved_nums = [n for n, s in pr_items if s == "approved"]
        open_nums = [n for n, s in pr_items if s == "open"]

        if len(pr_items) == 1:
            n, status = pr_items[0]
            label = {"merged": "merged", "approved": "approved"}.get(status, "in review")
            subtitle = f"PR #{n} ({label})"
        elif merged_nums and (approved_nums or open_nums):
            rest_cnt = len(approved_nums) + len(open_nums)
            if len(merged_nums) == 1:
                subtitle = f"PR #{merged_nums[0]} merged · {rest_cnt} in review"
            else:
                subtitle = f"{len(merged_nums)} merged · {rest_cnt} in review"
        elif approved_nums and open_nums:
            subtitle = f"{len(approved_nums)} approved · {len(open_nums)} in review"
        else:
            nums = ", ".join(f"#{n}" for n, _ in pr_items[:2])
            if len(pr_items) > 2:
                nums += f" (+{len(pr_items) - 2})"
            status = pr_items[0][1]
            label = {"merged": "merged", "approved": "approved"}.get(status, "in review")
            subtitle = f"PRs {nums} ({label})"

        rows.append(
            {
                "title": shorten_repo_name(item["name"]),
                "subtitle": subtitle,
                "color": item["lang_color"],
            }
        )
    return rows


def render_svg(theme_name: str, stats: dict) -> str:
    t = THEMES[theme_name]
    days: list[dict] = stats["days_28"]
    max_cnt = max((d["contributionCount"] for d in days), default=1)
    max_log = math.log1p(max(1, max_cnt))

    bar_w = 7.5
    gap = 3.2
    x0 = 18.0
    baseline = 112.0
    max_h = 36.0
    bars_svg = []
    for i, day in enumerate(days):
        cnt = int(day["contributionCount"])
        x = x0 + i * (bar_w + gap)
        h = 3.0 if cnt == 0 else max(6.0, (math.log1p(cnt) / max_log) * max_h)
        y = baseline - h
        color = t["bars"][bar_level(cnt, max_cnt)]
        date_str = escape(day["date"])
        bars_svg.append(
            f'  <rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="2" fill="{color}"><title>{date_str}: {cnt}</title></rect>'
        )
    bars_block = "\n".join(bars_svg)

    total_year = int(stats["total_year"])
    total_str = f"{total_year:,}"
    total_num_w = sum(7.0 if ch == "," else 13.5 for ch in total_str)
    total_label_x = round(18 + total_num_w + 8, 1)
    private_cnt = int(stats["private"])
    public_commits = int(stats["commits"])
    if private_cnt > 0:
        headline_sub = "contributions in the past year"
        mid_footer = f"{public_commits} public · {private_cnt} private"
    else:
        headline_sub = "contributions in the past year"
        mid_footer = f"{public_commits} commits · {stats['prs_total']} PRs · {stats['issues']} issues"

    start_label = fmt_short_date(days[0]["date"]) if days else ""
    end_label = fmt_short_date(days[-1]["date"]) if days else ""
    month_label = fmt_month_year(days[-1]["date"]) if days else ""

    merged_cnt = stats["ext_merged"]
    approved_cnt = stats["ext_approved"]
    open_cnt = stats["ext_open"]
    ext_total = merged_cnt + approved_cnt + open_cnt
    ext_repos = stats["ext_repo_count"]
    ext_str = str(ext_total)
    ext_label_x = 368 + len(ext_str) * 14 + 8

    segs = build_segments([("merged", merged_cnt), ("approved", approved_cnt), ("open", open_cnt)], 368, 232)
    seg_lines = "\n".join(
        f'  <rect x="{sx}" y="74" width="{sw}" height="10" rx="3" fill="{t[key]}" />'
        for key, sx, sw in segs
    )

    active_rows = stats["active_rows"]
    row_y_starts = [46, 80, 114]
    active_lines = []
    for idx, row in enumerate(active_rows[:3]):
        cy = row_y_starts[idx]
        dot_color = row["color"] or t["fallback_lang"]
        active_lines.append(f'  <circle cx="654" cy="{cy}" r="3.8" fill="{escape(dot_color)}" />')
        active_lines.append(
            f'  <text x="665" y="{cy + 3.5}" fill="{t["text"]}" font-family="\'SFMono-Regular\', Consolas, \'Liberation Mono\', Menlo, monospace" font-size="11" font-weight="600">{escape(row["title"])}</text>'
        )
        active_lines.append(
            f'  <text x="665" y="{cy + 16.5}" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" font-size="10.5">{escape(row["subtitle"])}</text>'
        )
    active_block = "\n".join(active_lines)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="142" viewBox="0 0 880 142" role="img" aria-label="GitHub Activity Snapshot ({escape(month_label)})">
  <title>GitHub Activity Snapshot</title>

  <!-- Panel 1: 28-day live contribution pulse (x=0..336) -->
  <rect x="0.5" y="0.5" width="335" height="141" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1" />
  <text x="18" y="25" fill="{t['muted']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10" letter-spacing="1.0">ACTIVITY · LAST 28 DAYS</text>
  <text x="318" y="25" text-anchor="end" fill="{t['dim']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10">{escape(month_label)}</text>

  <text x="18" y="56" fill="{t['text']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="25" font-weight="600">{escape(total_str)}</text>
  <text x="{total_label_x}" y="56" fill="{t['muted']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="12">{escape(headline_sub)}</text>

{bars_block}

  <text x="18" y="129" fill="{t['dim']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="9.5">{escape(start_label)}</text>
  <text x="168" y="129" text-anchor="middle" fill="{t['muted']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="9.5">{escape(mid_footer)}</text>
  <text x="318" y="129" text-anchor="end" fill="{t['dim']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="9.5">{escape(end_label)}</text>

  <!-- Panel 2: Upstream OSS breakdown (x=350..618, width=268) -->
  <rect x="350.5" y="0.5" width="267" height="141" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1" />
  <text x="368" y="25" fill="{t['muted']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10" letter-spacing="1.0">UPSTREAM OPEN SOURCE</text>

  <text x="368" y="56" fill="{t['text']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="25" font-weight="600">{escape(ext_str)}</text>
  <text x="{ext_label_x}" y="56" fill="{t['muted']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" font-size="12">PRs across {ext_repos} upstream repos</text>

{seg_lines}

  <circle cx="372" cy="104" r="3.5" fill="{t['merged']}" />
  <text x="381" y="107.5" fill="{t['body']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10.5">{merged_cnt} merged</text>

  <circle cx="448" cy="104" r="3.5" fill="{t['approved']}" />
  <text x="457" y="107.5" fill="{t['body']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10.5">{approved_cnt} approved</text>

  <circle cx="536" cy="104" r="3.5" fill="{t['open']}" />
  <text x="545" y="107.5" fill="{t['body']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10.5">{open_cnt} open</text>

  <text x="368" y="129" fill="{t['dim']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="9.5">+ review landed in otel-python #6003</text>

  <!-- Panel 3: Currently active in (x=632..880, width=248) -->
  <rect x="632.5" y="0.5" width="247" height="141" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1" />
  <text x="650" y="24" fill="{t['muted']}" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="10" letter-spacing="1.0">CURRENTLY ACTIVE IN</text>

{active_block}
</svg>
"""


def collect_stats(login: str, token: str) -> dict:
    data = graphql_request(token, {"login": login, "prQuery": f"is:pr author:{login} -user:{login}"})
    contrib = data["user"]["contributionsCollection"]
    all_days = [
        day
        for week in contrib["contributionCalendar"]["weeks"]
        for day in week["contributionDays"]
    ]
    days_28 = all_days[-28:]
    prs = [node for node in data["search"]["nodes"] if node and node.get("repository")]
    ext_merged = ext_approved = ext_open = 0
    repos_seen = set()
    for pr in prs:
        status = classify_pr(pr)
        if status == "closed":
            continue
        repos_seen.add(pr["repository"]["nameWithOwner"])
        if status == "merged":
            ext_merged += 1
        elif status == "approved":
            ext_approved += 1
        else:
            ext_open += 1

    return {
        "total_year": contrib["contributionCalendar"]["totalContributions"],
        "commits": contrib["totalCommitContributions"],
        "prs_total": contrib["totalPullRequestContributions"],
        "issues": contrib["totalIssueContributions"],
        "private": contrib["restrictedContributionsCount"],
        "days_28": days_28,
        "ext_merged": ext_merged,
        "ext_approved": ext_approved,
        "ext_open": ext_open,
        "ext_repo_count": len(repos_seen),
        "active_rows": summarize_active_repos(prs, limit=3),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--login", default="manoj-ck2008")
    parser.add_argument("--assets-dir", type=Path, default=Path("assets"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    token = os.environ.get("PROFILE_STATS_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Error: PROFILE_STATS_TOKEN or GITHUB_TOKEN is required.", file=sys.stderr)
        return 1

    try:
        stats = collect_stats(args.login, token)
    except urllib.error.HTTPError as exc:
        print(f"GitHub API HTTP error {exc.code}: {exc.reason}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"Error fetching GitHub stats: {exc}", file=sys.stderr)
        return 1

    print(
        f"Stats for {args.login}: total_year={stats['total_year']} "
        f"(public_commits={stats['commits']}, private={stats['private']}), "
        f"upstream={stats['ext_merged']} merged / {stats['ext_approved']} approved / {stats['ext_open']} open "
        f"across {stats['ext_repo_count']} repos"
    )

    if args.dry_run:
        print("Dry run: SVG files not written.")
        return 0

    args.assets_dir.mkdir(parents=True, exist_ok=True)
    for theme_name in ("dark", "light"):
        out_path = args.assets_dir / f"activity-{theme_name}.svg"
        svg_text = render_svg(theme_name, stats)
        out_path.write_text(svg_text, encoding="utf-8", newline="\n")
        print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
