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


def render(stats, theme="dark"):
    palettes = {
        "dark": ("#24231F", "#5A5448", "#F3EBDD", "#D99072", "#B9C0A5"),
        "light": ("#F3EBDD", "#C6BBAA", "#24231F", "#A34F36", "#66705A"),
    }
    background, rule, ink, rust, olive = palettes[theme]
    date = datetime.now(timezone.utc).date().isoformat()
    summary = escape(", ".join(f"{name}: {value:,}" for name, value in stats))
    cells = []
    for i, (name, value) in enumerate(stats):
        x = 106 + (i % 2) * 208
        y = 97 + (i // 2) * 88
        color = (ink, ink, rust, olive)[i]
        cells.append(f"""
    <text x="{x}" y="{y}" fill="{color}" font-size="39" font-weight="700">{value:,}</text>
    <text x="{x}" y="{y + 25}" fill="{ink}" font-size="17">{escape(name)}</text>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240" role="img" aria-labelledby="title desc">
  <title id="title">Public GitHub activity on {date} UTC</title>
  <desc id="desc">{summary}. Stars count owned public repositories, excluding forks. PRs count public repositories outside this account.</desc>
  <rect x="0.5" y="0.5" width="419" height="239" rx="6" fill="{background}" stroke="{rule}"/>
  <g font-family="ui-monospace, SFMono-Regular, Consolas, monospace" font-size="13" fill="{ink}">
    <text x="18" y="29" letter-spacing="0.7">PUBLIC ACTIVITY</text>
    <text x="402" y="29" text-anchor="end">{date} UTC</text>
  </g>
  <path d="M18 46H402M210 61V221M18 139H402" fill="none" stroke="{rule}"/>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif" text-anchor="middle">
    {''.join(cells)}
  </g>
</svg>
"""


def main():
    login = os.environ["GITHUB_REPOSITORY_OWNER"]
    data = account_stats(login)
    output = Path("dist")
    output.mkdir(parents=True, exist_ok=True)
    (output / "github-stats.svg").write_text(render(data), encoding="utf-8")
    (output / "github-stats-light.svg").write_text(render(data, theme="light"), encoding="utf-8")


if __name__ == "__main__":
    main()
