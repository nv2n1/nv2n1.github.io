#!/usr/bin/env python3
"""Clean legacy HTML artifacts, corrupted CLI flags, and missing descriptions in man-src/."""
import html
import json
import os
import re
import sys

CODE_OR_PRE_RE = re.compile(r"(<(?:code|pre)(?:\s[^>]*)?>)(.*?)(</(?:code|pre)>)", re.S | re.I)
PROSE_FLAG_ENDASH_RE = re.compile(
    r"(?:(?<=^)|(?<=[\s(\[‘'\"\\>])|(?<=&#8216;)|(?<=&#8220;))(?:&#8211;|\u2013)(?=[a-zA-Z][a-zA-Z0-9_-]*)"
)
ROFF_ITALIC_RE = re.compile(r"<i>,([^<\n]+?)/</i>")
EMPTY_DT_DD_RE = re.compile(r"<dt>\s*</dt>|<dd>\s*</dd>", re.I)
BR_RE = re.compile(r"<br\s*/?>", re.I)
WBR_RE = re.compile(r"</?wbr\s*/?>", re.I)
TAG_RE = re.compile(r"<[^>]+>")
TITLE_RE = re.compile(r'^title:\s*"?([^"\n]+)"?\s*$', re.M)
NAME_RE = re.compile(r'^name:\s*"?([^"\n]+)"?\s*$', re.M)
SECTION_RE = re.compile(r'^section:\s*"?([^"\n]+)"?\s*$', re.M)


def fix_code_endashes(match):
    open_tag, inner, close_tag = match.groups()
    fixed = inner.replace("&#8211;", "--").replace("\u2013", "--")
    return f"{open_tag}{fixed}{close_tag}"


def extract_description(front, body):
    """Extract a clean one-line description from the leading body text or front matter."""
    before_h2 = re.split(r"<h2\b", body, maxsplit=1, flags=re.I)[0]
    text = TAG_RE.sub(" ", before_h2)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    # Ignore empty or punctuation-only fragments
    if len(text) >= 12 and not text.startswith("SYNOPSIS"):
        if len(text) > 160:
            cut = text[:157].rsplit(" ", 1)[0]
            text = (cut if len(cut) > 80 else text[:157]) + "..."
        return text
    name_m = NAME_RE.search(front)
    sec_m = SECTION_RE.search(front)
    if name_m and sec_m:
        return f"{name_m.group(1)}({sec_m.group(1)}) Linux manual page"
    title_m = TITLE_RE.search(front)
    if title_m:
        return f"{title_m.group(1)} Linux manual page"
    return "Linux manual page"


def clean_file(path):
    with open(path, encoding="utf-8") as f:
        orig = f.read()
    if not orig.startswith("---"):
        return False
    parts = orig.split("---", 2)
    if len(parts) < 3:
        return False
    front, body = parts[1], parts[2]

    new_body = CODE_OR_PRE_RE.sub(fix_code_endashes, body)
    new_body = PROSE_FLAG_ENDASH_RE.sub("--", new_body)
    new_body = ROFF_ITALIC_RE.sub(r"<i>\1</i>", new_body)
    new_body = EMPTY_DT_DD_RE.sub("", new_body)
    new_body = BR_RE.sub("<br/>", new_body)
    new_body = WBR_RE.sub("", new_body)

    new_front = front
    if not re.search(r"^description:", front, re.M):
        desc = extract_description(front, new_body)
        desc_yaml = json.dumps(desc, ensure_ascii=False)
        new_front = front.rstrip("\n") + f"\ndescription: {desc_yaml}\n"

    updated = f"---{new_front}---{new_body}"
    if updated == orig:
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(updated)
    return True


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "man-src"
    changed = 0
    total = 0
    for dp, _, files in os.walk(root):
        for fn in sorted(files):
            if not fn.endswith(".md") or fn == "_index.md":
                continue
            total += 1
            if clean_file(os.path.join(dp, fn)):
                changed += 1
    print(f"Scanned {total} man pages, updated {changed} files.")


if __name__ == "__main__":
    main()
