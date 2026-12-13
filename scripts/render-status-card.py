import html
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "status.svg"


def parse_timestamp(value):
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def age_label(value, now):
    timestamp = parse_timestamp(value)
    if timestamp is None:
        return "unknown"
    minutes = max(1, round((now - timestamp).total_seconds() / 60))
    if minutes < 60:
        return f"{minutes}m ago"
    if minutes < 2880:
        return f"{round(minutes / 60)}h ago"
    return f"{round(minutes / 1440)}d ago"


def activity(repo, now):
    if repo.get("archived"):
        return "Archived", "#f85149"
    timestamp = parse_timestamp(repo.get("pushed_at"))
    if timestamp is None:
        return "Inactive", "#d29922"
    age = (now - timestamp).total_seconds()
    if age < 7 * 86400:
        return "Active", "#3fb950"
    if age < 30 * 86400:
        return "Recently updated", "#58a6ff"
    return "Inactive", "#d29922"


def text(value):
    return html.escape(str(value or ""), quote=True)


def render(snapshot):
    now = datetime.now(timezone.utc)
    repositories = snapshot.get("repositories", [])
    row_height = 56
    height = 94 + row_height * len(repositories)
    rows = []
    for index, repo in enumerate(repositories):
        label, color = activity(repo, now)
        release = repo.get("release") or {}
        version = release.get("tag_name") or "No release"
        y = 56 + index * row_height
        rows.append(
            f'''    <g transform="translate(20 {y})">
      <rect width="720" height="48" rx="9" fill="#161b22" stroke="#30363d"/>
      <rect width="4" height="48" rx="2" fill="{color}"/>
      <circle cx="22" cy="24" r="5" fill="{color}"/>
      <text x="40" y="29" fill="#e6edf3" class="name">{text(repo.get("name"))}</text>
      <text x="485" y="29" fill="#58a6ff" class="version">{text(version)}</text>
      <text x="570" y="29" fill="{color}" class="activity">{text(label)} · {text(age_label(repo.get("pushed_at"), now))}</text>
    </g>'''
        )
    if not rows:
        rows.append('    <text x="28" y="88" fill="#f85149" class="activity">No repository data available</text>')
    state = "CONNECTED" if repositories else "FAILED"
    state_color = "#3fb950" if repositories else "#f85149"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{height}" viewBox="0 0 760 {height}">
  <rect width="760" height="{height}" rx="18" fill="#0d1117"/>
  <style>text{{font-family:Inter,Segoe UI,Arial,sans-serif}}.name{{font-size:13px;font-weight:700}}.version{{font-size:13px;font-weight:700}}.activity{{font-size:11px;font-weight:700}}</style>
  <text x="28" y="38" fill="#8b949e" font-size="13" font-weight="800" letter-spacing="2">HOS / LIVE DEVELOPMENT</text>
  <text x="625" y="38" fill="{state_color}" font-size="11" font-weight="800" letter-spacing="1">{state}</text>
{chr(10).join(rows)}
</svg>
'''


def main():
    snapshot = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    OUTPUT.write_text(render(snapshot), encoding="utf-8")
    print(f"Wrote {len(snapshot.get('repositories', []))} repositories to {OUTPUT}")


if __name__ == "__main__":
    main()
