"""Render a compact card from public GitHub account data."""

import json
import os
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

API = "https://api.github.com"


def fetch(path, **params):
    query = "?" + urlencode(params) if params else ""
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "github-profile-stats",
    }
    if token := os.getenv("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = Request(f"{API}{path}{query}", headers=headers)
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def account_stats(login):
    user_path = "/users/" + quote(login, safe="")
    user = fetch(user_path)
    stars = 0
    page = 1
    while True:
        repos = fetch(f"{user_path}/repos", type="owner", per_page=100, page=page, sort="full_name")
        stars += sum(repo["stargazers_count"] for repo in repos if not repo["fork"] and not repo["private"])
        if len(repos) < 100:
            break
        page += 1

    def upstream_count(state):
        result = fetch(
            "/search/issues",
            q=f"is:pr is:public author:{login} -user:{login} is:{state}",
            per_page=1,
        )
        if result["incomplete_results"]:
            raise RuntimeError("GitHub returned incomplete pull request results")
        return result["total_count"]

    return (
        ("Public repos", user["public_repos"]),
        ("Stars", stars),
        ("Merged PRs", upstream_count("merged")),
        ("Open PRs", upstream_count("open")),
    )


def render(stats):
    date = datetime.now(timezone.utc).date().isoformat()
    summary = escape(", ".join(f"{name}: {value:,}" for name, value in stats))
    cells = []
    for i, (name, value) in enumerate(stats):
        x = 100 + i * 200
        color = ("#FDE047", "#F8FAFC", "#4ADE80", "#38BDF8")[i]
        cells.append(f"""
    <text x="{x}" y="88" fill="{color}" font-size="40" font-weight="700">{value:,}</text>
    <text x="{x}" y="119" fill="#CBD5E1" font-size="20">{escape(name)}</text>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="800" height="144" viewBox="0 0 800 144" role="img" aria-labelledby="title desc">
  <title id="title">Public GitHub activity on {date} UTC</title>
  <desc id="desc">{summary}. Stars exclude forks. PRs exclude personal repositories.</desc>
  <rect x="1" y="1" width="798" height="142" rx="14" fill="#10131B" stroke="#344155" stroke-width="2"/>
  <g font-family="monospace" font-size="16" fill="#CBD5E1">
    <text x="26" y="30" fill="#FDE047">~/activity</text>
    <text x="774" y="30" text-anchor="end">{date} UTC</text>
  </g>
  <path d="M200 52v68M400 52v68M600 52v68" stroke="#344155"/>
  <g font-family="Arial, sans-serif" text-anchor="middle">
    {''.join(cells)}
  </g>
</svg>
"""


if __name__ == "__main__":
    login = os.environ["GITHUB_REPOSITORY_OWNER"]
    output = Path("dist/github-stats.svg")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(account_stats(login)), encoding="utf-8")
