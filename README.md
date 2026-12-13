# HOS PULSE

Live GitHub development widgets for Notion and static websites.

HOS PULSE is a dependency-free HTML/CSS/JavaScript application. It reads public repository data from the GitHub REST API and renders a compact banner, an expanded repository card, or a portfolio dashboard.

## Quick start

1. Open `index.html` in a browser, or serve this folder with any static web server.
2. Use a URL such as:

   `index.html?owner=re1mon&repos=HOS_HARVEST_STANDALONE&view=card&theme=dark`

3. Open `generator.html` to build a shareable configuration URL.

No GitHub token, server, build step, Python installation, Houdini installation, or paid service is required for public repositories.

With no `repos` parameter, the dashboard requests the six initial HOS repositories and renders one card per repository. Each card shows inferred activity state, last commit time, latest release, and direct GitHub links.

For Notion's file-upload embed, use `notion-widget.html`. It is a standalone compact widget with inline CSS and JavaScript; upload it through a Notion `/embed` block when an external GitHub Pages iframe is shown only as “view in browser”.

## Supported parameters

| Parameter | Values | Default |
| --- | --- | --- |
| `owner` | GitHub username | `re1mon` |
| `repos` | comma-separated repository names | HOS repositories |
| `view` | `compact`, `card`, `dashboard` | `dashboard` |
| `theme` | `dark`, `light`, `auto` | `dark` |
| `accent` | CSS color value | `#58A6FF` |
| `title` | custom dashboard title | `HOS PULSE` |
| `commits` | 0–10 | `3` |
| `refresh` | seconds, minimum 300 | `900` |
| `hide` | comma-separated `description`, `stats`, `commits`, `release` | none |

## Current limitation

The first milestone uses unauthenticated GitHub REST requests. GitHub rate limits are detected and cached data is shown when available. The project is published at `https://re1mon.github.io/HOS_PULSE/` through GitHub Pages.

## Development

The implementation is intentionally readable: `js/config.js` parses and sanitizes configuration, `js/cache.js` handles storage, `js/github-api.js` owns API calls, and `js/widgets.js` renders the three display modes.

Run the local smoke checks with:

```powershell
powershell -ExecutionPolicy Bypass -File tests/smoke.ps1
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for the current development record and known limitations.
