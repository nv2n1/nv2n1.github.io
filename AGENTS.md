# AGENTS.md

Instructions for AI coding agents working in this repository. It builds
[www.systutorials.com](https://www.systutorials.com/) with Hugo from
`content/` and `layouts/`.

## Workflow

- Deliver every change through a PR. Work in a git worktree created
  from an up-to-date `main`:

      git fetch origin
      git pull --ff-only origin main   # on the main checkout
      git worktree add <path> -b <branch> main

  Never commit to `main` directly, and never base a worktree on the
  session checkout: it may sit on an unrelated branch. Create the PR
  from the worktree and stop for human review and merge.
- Sweep merged worktrees before creating a new one.

## Adding a blog post

Posts live in `content/posts/YYYY-MM-DD-slug.md`. Copy the front matter
shape from a recent post:

    ---
    title: "Post Title"
    date: 2026-12-12 00:30:00 +0000
    modified: 2026-12-12 00:30:00 +0000
    author: "Eric Ma"
    authors: [zma]
    layout: post
    categories: [category-slug]
    canonical: /post-slug/
    url: /post-slug/
    ---

Rules that have bitten before:

- **Never use a future date.** Hugo silently skips posts whose `date`
  is in the future at build time and the page simply does not render.
  Use a UTC timestamp already in the past.
- `canonical` and `url` are site-root paths; keep them identical to
  each other and to the file's slug.
- Pick an existing `categories` slug. `data/topics.yml` maps categories
  to titles, academies and learning paths, and the layouts consume it;
  unmapped categories fall back to the raw slug. Hugo generates the
  `/category/<slug>/` pages from front matter, so no category page
  needs hand-editing. A brand-new category additionally needs a
  `data/topics.yml` mapping and a section in the hub page (below).

### Update the hand-maintained index pages

Four index pages are maintained by hand and go stale if skipped. For
every new post:

1. `content/ai-engineering-hub.md`: for AI posts, add a link under the
   matching topic section.
2. `content/categories.md`: bump the category count in parentheses.
3. `content/archive.md`: update the total post count and the
   `YYYY (n)` per-year count.
4. `content/archive/YYYY.md`: add an `<li>` with `<time>` in date
   order, and update the year's post count.

Recount instead of incrementing blindly; counts have gone stale before:

    ls content/posts | grep -c '^20'

(`_index.md` is the only non-post file in the directory.)

### Verify the build

    hugo --quiet -d /tmp/hugo-test-build

- The build takes several minutes because the repo ships the Linux
  manual pages (~116k files). Run it with a long timeout or in the
  background; do not assume it hung.
- Then check in the output: the new page exists at
  `<outdir>/<url-slug>/index.html` with the right `<title>`, the post
  link appears on the hub and year-archive pages, and the counts render
  correctly.

## Writing style

- No em dashes. Use commas, colons, parentheses or plain hyphens.
- No manual `**On this page:**` inline TOC lines in posts; `layouts/posts/single.html` renders the collapsible table of contents automatically.
- Keep it simple; do not repeat content; link to canonical pages
  instead of duplicating them.
- Date-stamp time-sensitive claims (prices, versions, benchmarks) and
  verify internal links point to pages that exist.

## Do not touch

- `man-src/` and the man-page chunks: generated content maintained by
  `scripts/`; `scripts/gen-man-sitemap.py` wires the man-page sitemap
  in CI.
- `public/` and `resources/`: gitignored build output.
- `worktree/` inside the main checkout: it holds other agents' git
  worktrees.
- `scripts/gen-category-pages.py` targets the old WordPress `_posts/`
  layout and is stale. The categories index (`content/categories.md`)
  is hand-maintained; do not rely on the script.
