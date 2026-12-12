#!/usr/bin/env python3
"""Validate category and author front matter against data/topics.yml and data/authors.yml.

Category, author, and archive index pages are rendered dynamically by Hugo
templates (layouts/_default/categories.html, authors.html, archive.html,
archive-year.html), so no static markdown regeneration is needed.

Usage: python3 scripts/gen-category-pages.py
"""

import collections
import glob
import os
import sys

import yaml


def main():
    with open("data/topics.yml", encoding="utf-8") as f:
        topics = yaml.safe_load(f)
    with open("data/authors.yml", encoding="utf-8") as f:
        authors = yaml.safe_load(f) or {}

    cat_counts = collections.Counter()
    author_counts = collections.Counter()
    errors = 0

    for path in sorted(glob.glob("content/posts/*.md")):
        if os.path.basename(path) == "_index.md":
            continue
        with open(path, encoding="utf-8") as f:
            txt = f.read()
        parts = txt.split("---", 2)
        if len(parts) < 3:
            continue
        fm = yaml.safe_load(parts[1]) or {}
        for cat in fm.get("categories") or []:
            cat_counts[cat] += 1
            if cat not in topics.get("categories", {}):
                print(f"ERROR: unknown category '{cat}' in {path}", file=sys.stderr)
                errors += 1
        for author in fm.get("authors") or []:
            author_counts[author] += 1
            if author not in authors:
                print(f"ERROR: unknown author '{author}' in {path}", file=sys.stderr)
                errors += 1

    print(f"Validated {sum(cat_counts.values())} category tags across {len(cat_counts)} categories and {len(author_counts)} authors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
