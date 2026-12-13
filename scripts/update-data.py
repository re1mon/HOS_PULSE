import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

OWNER = os.environ.get("HOS_PULSE_OWNER", "re1mon")
REPOS = [
    "HOS_HARVEST_STANDALONE",
    "HOS_HOUDINI_PRIVACY_CLEANER",
    "HOS_ARTWORK_EXTRACTOR",
    "HOS_Material_Library_Manager",
    "HOS_Perfect_Dark",
    "HOS_ATLAS",
]
ROOT = Path(__file__).resolve().parents[1]


def get_json(path):
    request = Request(
        "https://api.github.com" + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "HOS-PULSE-data-refresh",
        },
    )
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def main():
    repositories = []
    for name in REPOS:
        try:
            repo = get_json(f"/repos/{OWNER}/{name}")
            release = None
            try:
                release = get_json(f"/repos/{OWNER}/{name}/releases/latest")
            except (HTTPError, URLError):
                pass
            repositories.append({
                "name": repo.get("name"),
                "full_name": repo.get("full_name"),
                "html_url": repo.get("html_url"),
                "description": repo.get("description"),
                "pushed_at": repo.get("pushed_at"),
                "archived": repo.get("archived", False),
                "stargazers_count": repo.get("stargazers_count", 0),
                "forks_count": repo.get("forks_count", 0),
                "open_issues_count": repo.get("open_issues_count", 0),
                "release": {
                    "tag_name": release.get("tag_name"),
                    "name": release.get("name"),
                    "published_at": release.get("published_at"),
                    "html_url": release.get("html_url"),
                } if release else None,
            })
        except (HTTPError, URLError, TimeoutError) as error:
            print(f"Warning: {name}: {error}")
        time.sleep(0.2)

    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "owner": OWNER,
        "repositories": repositories,
    }
    (ROOT / "data.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(repositories)} repositories to data.json")


if __name__ == "__main__":
    main()
