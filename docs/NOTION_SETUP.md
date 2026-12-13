# Notion setup

## Goal

Embed one live HOS PULSE dashboard in a Notion documentation page. The dashboard renders one card per configured repository and refreshes from public GitHub data.

## Steps

1. Deploy the contents of this folder to GitHub Pages or another static host.
2. Open the deployed `index.html` URL with `view=dashboard`.
3. If using the six default HOS repositories, use the base URL without a `repos` parameter.
4. In Notion, type `/embed` and paste the deployed widget URL.
5. Resize the embed so the cards have enough vertical space.
6. Open at least one Repository or Latest release link to verify that links work.

Example deployed URL:

```text
https://re1mon.github.io/HOS_PULSE/?owner=re1mon&view=dashboard&theme=dark&commits=3
```

For a custom repository set, add comma-separated names:

```text
https://re1mon.github.io/HOS_PULSE/?owner=re1mon&repos=HOS_HARVEST_STANDALONE,HOS_ATLAS&view=dashboard
```

## What each card shows

- `Active`, `Recently updated`, `Inactive`, or `Archived`: an inferred state based on GitHub activity and archive metadata.
- `Last commit`: the timestamp of the repository's latest push.
- `Recent development`: the latest configured commit messages.
- `Latest release`: the latest published release, when one exists.
- Repository and release links.

The widget does not claim that a project is officially abandoned. It reports observable GitHub activity only. Unauthenticated GitHub API limits can temporarily cause cached data or unavailable cards.

## If Notion only shows “view in browser”

Use the standalone file in the project root: `notion-widget.html`.

1. Download `notion-widget.html` from the GitHub repository.
2. In Notion, create a new `/embed` block.
3. Choose `Upload` instead of `Embed link`.
4. Select `notion-widget.html`.
5. Resize the uploaded widget block.

This file has no local CSS or JavaScript dependencies. It still reads public GitHub data directly, so it can update when opened. HTML execution inside uploaded Notion files is feature/version-dependent; if the upload displays the source as a file instead of rendering it, use the public URL in a browser or request a Notion workspace feature that supports HTML embeds.
