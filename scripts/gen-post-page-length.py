#!/usr/bin/env python3
"""Tag blog posts as short, compact, medium, or long by body word count.

Usage: python3 scripts/gen-post-page-length.py <content-dir> <output-dir>

Writes <output-dir>/post-page-length.json mapping each post's `url`
front matter path (e.g. "/how-to-make-tee-catch-the-stderr-only-in-linux/") to:

    "short"   body has fewer than COMPACT_MIN words
    "compact" body has COMPACT_MIN words but fewer than SHORT_MAX words
    "medium"  body has SHORT_MAX words but fewer than MEDIUM_MAX words
    "long"    body has MEDIUM_MAX words or more

The posts single.html layout reads this file through hugo.Data and places
the ad units accordingly (layouts/partials/ad-content.html); short pages
carry none. Data file is generated at build time
(.github/workflows/pages.yml), not committed.

Run locally: python3 scripts/gen-post-page-length.py content/posts data
"""
import html
import json
import os
import re
import sys

COMPACT_MIN = 150  # pages below this many body words count as short (0 ads)
SHORT_MAX = 300  # pages below this many body words count as compact (1 bottom ad)
MEDIUM_MAX = 800  # pages below this many body words count as medium

TAG_RE = re.compile(r"<[^>]+>")
URL_RE = re.compile(r'^url:\s*"?([^"\n]+)"?\s*$', re.M)


def page_length(path):
    """Return (url slug, body word count) for one post."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not text.startswith("---"):
        return None, 0
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, 0
    front, body = parts[1], parts[2]
    m = URL_RE.search(front)
    if not m:
        return None, 0
    words = len(TAG_RE.sub(" ", html.unescape(body)).split())
    return m.group(1).strip(), words


def main():
    src_dir, out_dir = sys.argv[1], sys.argv[2]
    tags = {}
    short = compact = medium = long_count = 0
    for dirpath, _, files in os.walk(src_dir):
        for name in sorted(files):
            if not name.endswith(".md") or name == "_index.md":
                continue
            slug, words = page_length(os.path.join(dirpath, name))
            if not slug:
                continue
            if words < COMPACT_MIN:
                tags[slug] = "short"
                short += 1
            elif words < SHORT_MAX:
                tags[slug] = "compact"
                compact += 1
            elif words < MEDIUM_MAX:
                tags[slug] = "medium"
                medium += 1
            else:
                tags[slug] = "long"
                long_count += 1
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "post-page-length.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(tags, f, sort_keys=True, separators=(",", ":"))
    print(f"{len(tags)} posts: {short} short, {compact} compact, {medium} medium, {long_count} long -> {out}")


if __name__ == "__main__":
    main()
