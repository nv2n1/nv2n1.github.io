#!/usr/bin/env python3
"""Validate rendered Hugo man-page markdown files.

Checks front matter, balanced HTML tags, no bare top-level text, no block
elements nested inside <p>, no href-less <a> tags, no <br> inside <pre>,
no undecoded non-ASCII numeric entities, no Ubuntu packaging boilerplate,
and no redundant leading <h2> heading (matching scripts/fix-man-headings.py).

Usage:
    python3 scripts/refresh-man-pages/validate.py <file-or-dir> [...]
"""
import argparse
from html.parser import HTMLParser
import json
import os
import re
import sys

REQUIRED_FM_KEYS = ("title", "name", "section", "letter", "url", "description")
PRESERVED_FM_KEYS = ("title", "name", "section", "letter", "url")
BLOCK_TAGS = frozenset({"p", "pre", "dl", "ul", "ol", "table", "h2", "h3", "div"})
VOID_TAGS = frozenset({"br", "hr", "img", "col", "wbr", "input", "meta", "link"})
LEADING_REDUNDANT_H2_RE = re.compile(
    r"^\s*<h2[^>]*>\s*(NAME|INTRO|INTRODUCTION|DESCRIPTION|SYNOPSIS)\s*</h2>",
    re.IGNORECASE,
)
UNRESOLVED_SO_RE = re.compile(
    r"<p>\s*See the file (?:(?:[^\s<]*/)?man[0-9a-zA-Z]+/[^\s<]+|[^\s/<]+\.[0-9][a-zA-Z0-9]*)\.\s*</p>"
)
HUGO_SHORTCODE_RE = re.compile(r"\{\{[<%]")
CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def parse_front_matter(text):
    """Split a man-src markdown file into (fm_dict, body) or raise ValueError."""
    if not text.startswith("---\n"):
        raise ValueError("missing opening front matter delimiter")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError("missing closing front matter delimiter")
    raw_fm = parts[0][4:]
    body = parts[1].lstrip("\n")
    fm = {}
    for line in raw_fm.splitlines():
        line = line.strip()
        if not line:
            continue
        if ":" not in line:
            raise ValueError(f"malformed front matter line: {line!r}")
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            try:
                fm[k] = json.loads(v)
            except ValueError as e:
                raise ValueError(f"invalid JSON string for {k}: {e}") from e
        else:
            fm[k] = v
    return fm, body


class _ManHTMLValidator(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.stack = []
        self.errors = []
        self.has_visible_text = False

    def _add(self, code, detail):
        # Cap duplicates of the same error code per page to keep reports compact.
        if sum(1 for c, _ in self.errors if c == code) < 3:
            self.errors.append((code, detail))

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attr_map = dict(attrs)
        if tag == "a" and "href" not in attr_map:
            self._add("hrefless_anchor", "<a> without href")
        if tag == "br" and "pre" in self.stack:
            self._add("br_in_pre", "<br> inside <pre>")
        if tag in BLOCK_TAGS and "p" in self.stack:
            self._add("block_in_p", f"<{tag}> nested inside <p>")
        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        if tag == "br" and "pre" in self.stack:
            self._add("br_in_pre", "<br/> inside <pre>")
        if tag in BLOCK_TAGS and "p" in self.stack:
            self._add("block_in_p", f"<{tag}/> nested inside <p>")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self._add("unbalanced_tags", f"unexpected </{tag}> with empty stack")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
            return
        if tag in self.stack:
            # Pop until matching tag to keep scanning without cascading noise.
            unclosed = []
            while self.stack and self.stack[-1] != tag:
                unclosed.append(self.stack.pop())
            self.stack.pop()
            self._add("unbalanced_tags",
                      f"</{tag}> closed unclosed <{', '.join(unclosed)}>")
        else:
            self._add("unbalanced_tags",
                      f"unexpected </{tag}> (open: <{self.stack[-1]}>)")

    def handle_data(self, data):
        if data.strip():
            self.has_visible_text = True
            if not any(t in BLOCK_TAGS for t in self.stack):
                snippet = data.strip()[:60]
                self._add("bare_text", f"bare text outside block: {snippet!r}")

    def handle_charref(self, name):
        self.has_visible_text = True
        try:
            cp = int(name[1:], 16) if name.lower().startswith("x") else int(name)
        except ValueError:
            self._add("numeric_entity", f"invalid charref &#{name};")
            return
        if cp >= 128:
            self._add("numeric_entity", f"undecoded non-ASCII entity &#{name};")

    def handle_entityref(self, name):
        self.has_visible_text = True

    def finish(self):
        if self.stack:
            self._add("unbalanced_tags",
                      f"unclosed tags at EOF: {', '.join(self.stack[:5])}")


def validate_content(text, existing_text=None):
    """Return a list of (code, detail) validation errors (empty means valid)."""
    errors = []
    try:
        fm, body = parse_front_matter(text)
    except ValueError as e:
        return [("front_matter", str(e))]

    for key in REQUIRED_FM_KEYS:
        if key not in fm or not isinstance(fm[key], str) or not fm[key].strip():
            errors.append(("front_matter", f"missing or empty {key!r}"))

    if existing_text is not None:
        try:
            old_fm, _ = parse_front_matter(existing_text)
        except ValueError:
            old_fm = None
        if old_fm is not None:
            for key in PRESERVED_FM_KEYS:
                if key in old_fm and fm.get(key) != old_fm[key]:
                    errors.append((
                        "front_matter_drift",
                        f"{key} changed: {old_fm[key]!r} -> {fm.get(key)!r}",
                    ))

    if LEADING_REDUNDANT_H2_RE.match(body):
        errors.append(("leading_redundant_h2",
                       "body starts with redundant NAME/SYNOPSIS/DESCRIPTION h2"))

    if "Packaged by Ubuntu (" in body:
        errors.append(("ubuntu_pkg_line", "Ubuntu packaging line leaked"))

    if UNRESOLVED_SO_RE.search(body):
        errors.append(("unresolved_so", "unresolved .so include stub"))

    if HUGO_SHORTCODE_RE.search(body):
        errors.append(("hugo_shortcode", "unescaped Hugo shortcode delimiter {{< or {{%"))

    m_ctrl = CONTROL_CHAR_RE.search(body)
    if m_ctrl:
        errors.append(("control_char", f"raw control byte 0x{ord(m_ctrl.group(0)):02x}"))

    parser = _ManHTMLValidator()
    parser.feed(body)
    parser.close()
    parser.finish()
    if not parser.has_visible_text:
        errors.append(("empty_body", "body has no visible text"))
    errors.extend(parser.errors)
    return errors


def validate_file(path, existing_path=None):
    """Validate a rendered markdown file on disk."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    existing_text = None
    if existing_path and os.path.isfile(existing_path):
        with open(existing_path, encoding="utf-8") as f:
            existing_text = f.read()
    return validate_content(text, existing_text=existing_text)


def _iter_md_files(paths):
    for p in paths:
        if os.path.isdir(p):
            for root, _, files in os.walk(p):
                for name in sorted(files):
                    if name.endswith(".md"):
                        yield os.path.join(root, name)
        elif os.path.isfile(p):
            yield p


def main():
    ap = argparse.ArgumentParser(
        description="Validate rendered man-src markdown files.")
    ap.add_argument("paths", nargs="+", help="Markdown files or directories")
    ap.add_argument("--json", action="store_true",
                    help="Emit JSON summary to stdout")
    args = ap.parse_args()

    total = 0
    failures = []
    for path in _iter_md_files(args.paths):
        total += 1
        errs = validate_file(path)
        if errs:
            failures.append({
                "path": path,
                "errors": [{"code": c, "detail": d} for c, d in errs],
            })

    if args.json:
        print(json.dumps({
            "total": total,
            "passed": total - len(failures),
            "failed": len(failures),
            "failures": failures,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"validated {total} files: {total - len(failures)} passed, "
              f"{len(failures)} failed")
        for item in failures[:20]:
            summary = "; ".join(f"{e['code']}: {e['detail']}"
                                for e in item["errors"])
            print(f"  FAIL {item['path']}: {summary}")
        if len(failures) > 20:
            print(f"  ... and {len(failures) - 20} more")

    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
