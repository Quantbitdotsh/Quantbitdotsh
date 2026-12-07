from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import subprocess

USERNAME = "Quantbitdotsh"
ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def api(path: str):
    result = subprocess.run(
        ["gh", "api", path],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def main() -> None:
    repos = api(f"users/{USERNAME}/repos?per_page=100&type=owner&sort=updated")
    repos = [repo for repo in repos if not repo["private"]]
    commits = 0
    languages: Counter[str] = Counter()
    for repo in repos:
        contributors = api(f"repos/{USERNAME}/{repo['name']}/contributors?per_page=100")
        commits += sum(
            contributor["contributions"]
            for contributor in contributors
            if contributor.get("login") == USERNAME
        )
        for language, size in api(f"repos/{USERNAME}/{repo['name']}/languages").items():
            languages[language] += size

    pinned = api_graphql(
        f'query {{ user(login: "{USERNAME}") {{ pinnedItems(first: 6, types: REPOSITORY) {{ totalCount }} }} }}'
    )
    snapshot = {
        "dateUtc": datetime.now(timezone.utc).date().isoformat(),
        "publicRepositories": len(repos),
        "githubLinkedCommits": commits,
        "stars": sum(repo["stargazers_count"] for repo in repos),
        "pinnedProjects": pinned["data"]["user"]["pinnedItems"]["totalCount"],
        "languages": dict(languages.most_common()),
    }
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "github-stats.json").write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (ASSETS / "github-stats.svg").write_text(render_svg(snapshot), encoding="utf-8")
    print(json.dumps({key: value for key, value in snapshot.items() if key != "languages"}))


def api_graphql(query: str):
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={query}"],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def render_svg(snapshot: dict) -> str:
    languages = snapshot["languages"]
    total = sum(languages.values()) or 1
    shares = [(name, size / total) for name, size in sorted(languages.items(), key=lambda item: -item[1])]
    if len(shares) > 4:
        shares = shares[:3] + [("Other", sum(share for _, share in shares[3:]))]
    palette = ["#7a5cff", "#ff9f1c", "#00e5ff", "#b6ff3b", "#ff2fb3"]
    metrics = [
        ("PUBLIC REPOS", snapshot["publicRepositories"]),
        ("LINKED COMMITS", snapshot["githubLinkedCommits"]),
        ("PINNED PROJECTS", snapshot["pinnedProjects"]),
        ("STARS", snapshot["stars"]),
    ]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="840" height="270" viewBox="0 0 840 270" role="img" aria-labelledby="title description">',
        '<title id="title">QUANTBIT public GitHub snapshot</title>',
        f'<desc id="description">Public repository and language statistics for {USERNAME}, generated from the GitHub API on {snapshot["dateUtc"]}.</desc>',
        '<rect width="840" height="270" rx="6" fill="#0d1117" stroke="#30363d"/>',
        '<g font-family="monospace">',
        '<text x="24" y="36" fill="#ffffff" font-size="17" font-weight="600">PUBLIC GITHUB SNAPSHOT</text>',
        f'<text x="24" y="60" fill="#8b949e" font-size="12">{USERNAME} · {snapshot["dateUtc"]} UTC · GitHub API</text>',
    ]
    for index, (label, value) in enumerate(metrics):
        x = 24 + index * 198
        parts.append(f'<text x="{x}" y="116" fill="#ffffff" font-size="30">{value}</text>')
        parts.append(f'<text x="{x}" y="138" fill="#8b949e" font-size="10">{label}</text>')
    parts.append('<text x="24" y="178" fill="#8b949e" font-size="11">LANGUAGES IN PUBLIC REPOSITORIES</text>')
    offset = 0.0
    for index, (name, share) in enumerate(shares):
        width = 792 * share
        parts.append(f'<rect x="{24 + offset:.2f}" y="192" width="{width:.2f}" height="10" fill="{palette[index % len(palette)]}"/>')
        parts.append(f'<text x="{24 + index * 198}" y="231" fill="#c9d1d9" font-size="12">{escape(name)} {share * 100:.1f}%</text>')
        offset += width
    parts.extend([
        '<text x="24" y="255" fill="#8b949e" font-size="10">Public data only. Counts are a dated snapshot, not a live activity claim.</text>',
        '</g></svg>',
    ])
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    main()
