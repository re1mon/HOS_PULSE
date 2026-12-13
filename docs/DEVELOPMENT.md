# Development record

## Milestone 01 — Foundation

### Completed

- Audited the project directory on 2026-12-13; it was empty and contained no prototype or Git metadata.
- Confirmed `gh` is not installed on the current Windows environment.
- Created `re1mon/HOS_PULSE`, pushed `main`, enabled GitHub Pages, and verified the live HTTPS widget.
- Added a static HTML/CSS/vanilla JavaScript application with no runtime dependencies.
- Added URL parsing and sanitization for owner, repositories, view, theme, accent, title, commit count, refresh interval, and hidden fields.
- Added GitHub repository, commit, latest-release, and repository-discovery request boundaries.
- Added a 15-minute cache with stale fallback support and in-memory fallback for iframe/private-storage restrictions.
- Added compact, expanded card, and dashboard renderers.
- Configured the default dashboard to show one card for each of the six initial HOS repositories.
- Added explicit last-commit and inferred activity text to every repository card.
- Added compact-list activity colors: green active, blue recently updated, amber inactive, and red archived.
- Added a GitHub Actions snapshot workflow for Notion uploads, refreshing `data.json` every 15 minutes without exposing credentials.
- Added a widget generator with URL preview and clipboard copy.
- Added explicit connection states and graceful missing-release/partial-failure handling.

### Technical decisions

- Public GitHub REST API only: no token can be exposed in a static frontend.
- Detailed commit and release requests are made for configured repositories; dashboard discovery is intentionally deferred to the generator/future dashboard optimization.
- Repository activity labels are inferred from timestamps and archived state; they are not claims about the maintainer's official status.
- Compact-list colors are functional status cues, not an official HOS branding standard.
- The initial license is MIT as a provisional default and should be confirmed before publication.

### Known limitations

- Notion iframe behavior has not been tested.
- No automated browser test runner is installed; the smoke script checks structure and key source markers only.
- Release download counts and repository exclusion controls are not yet exposed in the UI.
- Generator repository discovery is not yet wired to an owner search endpoint.

### Next validation

1. Run `tests/smoke.ps1`.
2. Serve the folder over HTTP and manually verify all three views with live public repositories.
3. Review the visual result at compact iframe widths.
4. Confirm the GitHub repository state and deployment method before any push.
