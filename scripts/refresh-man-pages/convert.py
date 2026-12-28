#!/usr/bin/env python3
"""Convert Ubuntu man pages into the systutorials.com man-src format.

Usage: python3 convert.py <batch-file> <outdir> <manifest.jsonl>

batch-file lines: "<section>:<name>" optionally followed by "add".

For each page: pick the best source file under /usr/share/man (plain
section beats *posix), run mandoc -Thtml, reshape the HTML into the
site's markup (h2 headings, dl/dt/dd, pre/code synopses, internal links
to /docs/linux/man/<sec>-<name>/), and emit Hugo markdown. Reports one
JSON line per page to <outdir>/report.jsonl.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import glob
import gzip
import html as htmllib
import json
import os
import re
import subprocess
import sys

MAN_ROOT = os.environ.get("MAN_ROOT", "/usr/share/man")

# Implementation-specific filename suffixes before the section number
# (e.g. sudo.ws.8.gz on Ubuntu 26.10). Shared with refresh_all.py.
IMPL_SUFFIXES = ("ws",)

# Block-level elements mandoc emits (ol for .Bl -enum lists). Nesting-aware
# handling matters for mdoc pages: mandoc puts <dl> directly inside <dd>.
BLOCK_TAGS = ("p", "pre", "dl", "ul", "ol", "table", "h2", "h3", "div")
TAG_RE = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)((?:\s[^>]*)?)>")

def top_level_blocks(x):
    """Spans (start, end) of top-level block elements in x, tracking tag
    depth so nested lists (e.g. <dl> inside <dd>) stay inside their parent.
    Text outside these spans is bare top-level text."""
    spans, start, depth = [], None, 0
    for m in TAG_RE.finditer(x):
        if m.group(2).lower() not in BLOCK_TAGS:
            continue
        if m.group(1):  # closing tag
            depth = max(0, depth - 1)
            if depth == 0 and start is not None:
                spans.append((start, m.end()))
                start = None
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return spans

def load_known_pages(manifest_path):
    """Map section -> set of lowercase page names, from the repo manifest."""
    known = {}
    with open(manifest_path, encoding="utf-8") as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue  # a few WP-export lines have raw quotes
            known.setdefault(e["section"], set()).add(e["name"].lower())
    return known

def find_source(sec, name):
    """Return (path, main_section) for a page, plain section first."""
    candidates = [f"{MAN_ROOT}/man{sec}/{name}.{sec}.gz",
                  f"{MAN_ROOT}/man{sec}/{name}.{sec}",
                  f"{MAN_ROOT}/man{sec}/{name}.{sec}posix.gz",
                  f"{MAN_ROOT}/man{sec}/{name}.{sec}posix"]
    for sfx in IMPL_SUFFIXES:
        candidates.append(f"{MAN_ROOT}/man{sec}/{name}.{sfx}.{sec}.gz")
        candidates.append(f"{MAN_ROOT}/man{sec}/{name}.{sfx}.{sec}")
    for c in candidates:
        if os.path.isfile(c):
            return c, sec
    hits = sorted(glob.glob(f"{MAN_ROOT}/man{sec}/{name}.{sec}*.gz"))
    if hits:
        plain = [h for h in hits
                 if re.match(rf"{re.escape(name)}\.{sec}\.gz$", os.path.basename(h))]
        posix = [h for h in hits if ".posix" in h]
        for h in plain + posix + hits:
            return h, sec
    # Case-insensitive fallback for mixed-case filenames (e.g. ttyS.4.gz,
    # EVP_CIPHER_CTX_new.3ssl.gz, Tcl_Alloc.3tcl.gz, F_ADD_SEALS.2const.gz)
    # when the repo's canonical name is lowercase.
    sec_dir = os.path.join(MAN_ROOT, f"man{sec}")
    if os.path.isdir(sec_dir):
        sfx_alt = "|".join(re.escape(s) for s in IMPL_SUFFIXES)
        pat = re.compile(
            rf"^{re.escape(name)}(?:\.(?:{sfx_alt}))?\.{re.escape(sec)}[a-z0-9_-]*(?:\.gz)?$",
            re.IGNORECASE,
        )
        ci_hits = sorted(
            os.path.join(sec_dir, fn)
            for fn in os.listdir(sec_dir)
            if pat.match(fn) and os.path.isfile(os.path.join(sec_dir, fn))
        )
        if ci_hits:
            plain_re = re.compile(
                rf"^{re.escape(name)}(?:\.(?:{sfx_alt}))?\.{re.escape(sec)}(?:\.gz)?$",
                re.IGNORECASE,
            )
            posix_re = re.compile(
                rf"\.{re.escape(sec)}posix(?:\.gz)?$",
                re.IGNORECASE,
            )
            plain = [h for h in ci_hits if plain_re.match(os.path.basename(h))]
            posix = [h for h in ci_hits if posix_re.search(os.path.basename(h))]
            for h in plain + posix + ci_hits:
                return h, sec
    return None, sec

def _read_raw(path):
    if path.endswith(".gz"):
        with gzip.open(path, "rb") as f:
            return f.read().decode("utf-8", "replace")
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()

_SO_DIRECTIVE_RE = re.compile(r"^\s*[.'][ \t]*so[ \t]+(\S+)(?:[ \t]+\\[\"#].*)?\s*$")
_ROFF_COMMENT_PREFIXES = ('.\\"', "'\\\"", '\\"', ".\\#", "\\#")

def _is_within_root(cand, root_real):
    try:
        return os.path.commonpath([root_real, os.path.realpath(cand)]) == root_real
    except ValueError:
        return False

def read_source(path, _depth=0, _seen=None):
    """Read roff source, following single-line `.so <target>` includes strictly
    within MAN_ROOT so mandoc (which receives stdin) renders the target page
    instead of a 1-line 'See the file manN/foo.N.' stub."""
    text = _read_raw(path)
    if _depth >= 5:
        return text
    seen = set(_seen) if _seen is not None else set()
    real_path = os.path.realpath(path)
    if real_path in seen:
        return text
    seen.add(real_path)

    non_comment = [
        line for line in text.splitlines()
        if line.strip() and not line.lstrip().startswith(_ROFF_COMMENT_PREFIXES)
    ]
    if len(non_comment) == 1:
        m = _SO_DIRECTIVE_RE.match(non_comment[0])
        if m:
            target = m.group(1).strip('"')
            if not target or os.path.isabs(target):
                return text
            root_real = os.path.realpath(MAN_ROOT)
            candidates = [
                os.path.join(MAN_ROOT, target),
                os.path.join(MAN_ROOT, target + ".gz"),
                os.path.join(os.path.dirname(path), target),
                os.path.join(os.path.dirname(path), target + ".gz"),
            ]
            for cand in candidates:
                if os.path.isfile(cand) and _is_within_root(cand, root_real):
                    if os.path.realpath(cand) in seen:
                        return text
                    return read_source(cand, _depth=_depth + 1, _seen=seen)
    return text

def run_mandoc(roff, timeout=30):
    p = subprocess.run(["mandoc", "-Thtml"], input=roff,
                       capture_output=True, text=True, timeout=timeout)
    return p.stdout

def cut_body(doc):
    m = doc.split('<table class="foot">')[0]
    m = m.split('<div class="manual-text">', 1)
    body = m[1] if len(m) == 2 else doc
    body = re.sub(r"</div>\s*$", "", body)  # manual-text closing div
    return body

def strip_attrs(x):
    x = re.sub(r'\s+class="[^"]*"', "", x)
    x = re.sub(r'\s+id="[^"]*"', "", x)
    return x

def wrap_bare_text(x):
    """Wrap bare top-level text runs (mandoc emits them for man pages whose
    text lines sit between .Bd displays without a .PP) in paragraphs."""
    out, pos = [], 0
    for start, end in top_level_blocks(x):
        seg = x[pos:start]
        if seg.strip():
            out.append("<p>" + seg.strip() + "</p>")
        else:
            out.append(seg)
        out.append(x[start:end])
        pos = end
    tail = x[pos:]
    if tail.strip():
        out.append("<p>" + tail.strip() + "</p>")
    else:
        out.append(tail)
    return "".join(out)

def unwrap_block_divs(x):
    """mandoc's <div class="Bd-indent"> wrappers: if the div's content holds
    block-level elements, drop the wrapper entirely (never nest blocks in a
    paragraph); if it holds only inline text, turn it into a paragraph."""
    open_re = re.compile(r"<div[^>]*>")
    while True:
        m = open_re.search(x)
        if not m:
            return x
        depth, j = 1, m.end()
        close = re.compile(r"<div[^>]*>|</div>")
        close_m = None
        for c in close.finditer(x, m.end()):
            if c.group(0) == "</div>":
                depth -= 1
                if depth == 0:
                    close_m = c
                    break
            else:
                depth += 1
        if close_m is None:  # unbalanced; bail out
            return x[:m.start()] + x[m.end():]
        inner = x[m.end():close_m.start()]
        if re.search(r"<(?:p|pre|dl|ul|ol|table|h[23]|div)[\s>]", inner):
            # keep block children, but wrap bare text runs (before, between,
            # or after them) in paragraphs so no text is left unwrapped
            x = x[:m.start()] + wrap_bare_text(inner) + x[close_m.end():]
        else:
            x = (x[:m.start()] + "<p>" + inner.strip() + "</p>"
                 + x[close_m.end():])

def fix_headings(x):
    x = re.sub(r"<section[^>]*>|</section>", "", x)
    # unwrap mandoc's in-page permalink anchors
    x = re.sub(r'<a[^>]*href="#[^"]*"[^>]*>(.*?)</a>', r"\1", x, flags=re.S)
    # .SS subheadings become h3 (site convention), .SH becomes h2
    x = re.sub(r"<h2[^>]*>(.*?)</h2>",
               lambda m: "<h3>" + m.group(1).strip() + "</h3>", x, flags=re.S)
    x = re.sub(r"<h1[^>]*>(.*?)</h1>",
               lambda m: "<h2>" + m.group(1).strip() + "</h2>", x, flags=re.S)
    x = unwrap_block_divs(x)
    x = re.sub(r"</?span[^>]*>|<hr\s*/?>", "", x)
    # safety net: wrap any bare top-level text left in the section
    x = wrap_bare_text(x)
    return x

def inline_text(x):
    t = re.sub(r"<[^>]+>", "", x)
    return re.sub(r"\s+", " ", htmllib.unescape(t)).strip()

def pre_text(x):
    """Text of a <pre> block, preserving layout newlines and indentation."""
    t = re.sub(r"<br\s*/?>", "\n", x)
    t = re.sub(r"<[^>]+>", "", t)
    t = htmllib.unescape(t)
    t = re.sub(r"\n{2,}", "\n", t)
    return t.strip("\n")

def p_synopsis_text(x):
    """Text of a <p> block in SYNOPSIS: keep only explicit <br/> line breaks,
    collapsing mandoc's soft HTML source wrapping and indentation into single spaces."""
    parts = re.split(r"<br\s*/?>", x, flags=re.I)
    lines = [inline_text(p) for p in parts]
    return "\n".join(line for line in lines if line)

def is_codeish(t):
    if "#include" in t or "#define" in t or "typedef" in t or "extern " in t:
        return True
    return bool(re.search(r"[);]\s*$", t, re.M))

def synopsis_to_pre(x):
    """Normalize the SYNOPSIS section into pre/code + prose paragraphs."""
    parts = re.split(r"(<h2>.*?</h2>)", x)
    for i, part in enumerate(parts):
        if part.startswith("<h2>") and inline_text(part).upper() == "SYNOPSIS":
            tail = parts[i + 1] if i + 1 < len(parts) else ""
            nxt = re.split(r"<h2>", tail, maxsplit=1)[0]
            blocks = [nxt[s:e] for s, e in top_level_blocks(nxt)]
            if not blocks:
                continue
            code, out, p_orig = [], [], []

            def flush_code():
                if code:
                    out.append("<pre><code>" + "\n".join(
                        htmllib.escape(c, quote=False) for c in code)
                        + "</code></pre>")
                    code.clear()

            for b in blocks:
                if b.startswith("<pre>"):
                    code.append(pre_text(b))
                elif b.startswith("<p>"):
                    flat, br = inline_text(b), p_synopsis_text(b)
                    if not flat.strip():
                        continue
                    if is_codeish(flat):
                        code.append(br)  # flush_code() does the escaping
                    else:
                        flush_code()
                        out.append("<p>" + htmllib.escape(flat, quote=False) + "</p>")
                        p_orig.append(br)
                else:
                    flush_code()
                    out.append(b)
            if code:
                flush_code()
            if len(out) == 1 and out[0].startswith("<p>") and p_orig:
                # single plain-paragraph synopsis (GNU help2man style), but keep
                # multi-sentence prose paragraphs (e.g. dbe(3)) as <p>
                single = p_orig[0]
                is_prose = bool(
                    re.search(r"(?<!\.)\.\s+[A-Z]", single)
                    or (len(single) > 120 and re.search(r"[a-z]\.$", single.rstrip()))
                )
                if not is_prose:
                    out = ["<pre><code>" + htmllib.escape(single, quote=False)
                           + "</code></pre>"]
            rest = tail[len(nxt):]
            parts[i + 1] = "\n" + "".join(out) + rest
            break
    return "".join(parts)

def clean_pre_brs(x):
    """Strip mandoc's <br/> inside body <pre> blocks: it sits next to a real
    newline, so keeping both double-spaces the code."""

    def fix(m):
        t = re.sub(r"\n?[ \t]*<br\s*/?>[ \t]*\n?", "\n", m.group(0))
        return re.sub(r"^<pre>\n", "<pre>", t)

    return re.sub(r"<pre>.*?</pre>", fix, x, flags=re.S)

def unwrap_html(x):
    parts = re.split(r"(<pre>.*?</pre>)", x, flags=re.S)
    out = []
    for p in parts:
        if p.startswith("<pre>"):
            out.append(p)
        else:
            p = re.sub(r"\n\s+", " ", p)
            # one definition-list item per line; easier to diff and review
            p = re.sub(r"(<dt>|<dd>)", r"\n\1", p)
            out.append(p)
    return "".join(out)

def _resolve_known(sec, name, known):
    """Resolve a man-page name against known[sec], matching either the raw
    lowercase name or its url_name() slug (e.g. mkfs.btrfs -> mkfs-btrfs)."""
    bucket = known.get(sec)
    if not bucket:
        return None
    low = name.lower()
    if low in bucket:
        return low
    slug = url_name(name).lower()
    if slug and slug in bucket:
        return slug
    return None


def _resolve_ref(sub, name, known):
    """Resolve a man reference name(sub) against known pages, guarding
    subsection-suffixed Tcl/Tk refs (e.g. file(3tcl), open(3tcl), source(3tcl),
    exit(3tcl)) from cross-linking to unrelated Section 3 C/POSIX/QuantLib pages."""
    if sub.lower() in ("3tcl", "3tk") and not name.lower().startswith(("tcl_", "tk_", "ttk_")):
        return None
    return _resolve_known(sub[0], name, known)


def linkify(x, known):
    """Turn name(N) references into links to existing repo pages."""
    # mdoc pages: mandoc emits .Xr references as href-less anchors
    # (<a class="link-man">sshd(8)</a>); give them site hrefs, and unwrap
    # the ones pointing at pages the site does not have
    def manlink(m):
        inner = m.group(1)
        mm = re.fullmatch(r"\s*([A-Za-z][A-Za-z0-9_.@+-]{0,60})"
                          r"\((\d[a-z]{0,6})\)\s*", inner)
        if not mm:
            # Unwrap non-manpage href-less anchors (e.g. upstream .Xr misused
            # for a bare URL as in acl(5)) so no href-less <a> leaks through.
            return inner
        name, sub = mm.group(1), mm.group(2)
        target = _resolve_ref(sub, name, known)
        if target:
            return (f'<a href="/docs/linux/man/{sub[0]}-{target}/">'
                    f"{name}</a>({sub})")
        return inner  # unknown target: plain text, like the old pages

    x = re.sub(r"<a(?![^>]*href=)(?:\s[^>]*)?>(.*?)</a>", manlink, x, flags=re.S)

    segs = re.split(r"(<pre>.*?</pre>|<a[^>]*>.*?</a>)", x, flags=re.S)
    for i, seg in enumerate(segs):
        if seg.startswith(("<pre>", "<a")):
            continue

        def bold_repl(m):
            # section number outside the tag: <b>sshd</b>(8)
            tag, name, sub = m.group(1), m.group(2), m.group(3)
            target = _resolve_ref(sub, name, known)
            if target:
                return (f"<{tag}><a href=\"/docs/linux/man/{sub[0]}-"
                        f"{target}/\">{name}</a></{tag}>({sub})")
            return m.group(0)

        def bold_inside_repl(m):
            # section number inside the tag: <i>libcurl(3)</i> (curl(1) style)
            tag, name, sub = m.group(1), m.group(2), m.group(3)
            target = _resolve_ref(sub, name, known)
            if target:
                return (f"<{tag}><a href=\"/docs/linux/man/{sub[0]}-"
                        f"{target}/\">{name}</a>({sub})</{tag}>")
            return m.group(0)

        def plain_repl(m):
            name, sub = m.group(1), m.group(2)
            target = _resolve_ref(sub, name, known)
            if target:
                return (f"<a href=\"/docs/linux/man/{sub[0]}-{target}/\">"
                        f"{name}</a>({sub})")
            return m.group(0)

        seg = re.sub(r"<([bi])>([A-Za-z][A-Za-z0-9_.@+-]{0,60})"
                     r"\((\d[a-z]{0,6})\)</\1>", bold_inside_repl, seg)
        seg = re.sub(r"<([bi])>([A-Za-z][A-Za-z0-9_.@+-]{0,60})</\1>"
                     r"\((\d[a-z]{0,6})\)", bold_repl, seg)
        # Re-split on anchors and HTML tags so plain_repl runs only on text
        # nodes (linking refs immediately after <p> without touching inside
        # newly-created <a> tags or tag attributes), and block partial suffix
        # matches after '.', '-', '+', or '@'.
        subsegs = re.split(r"(<a\b[^>]*>.*?</a>|<[^>]+>)", seg, flags=re.S)
        for j, sub in enumerate(subsegs):
            if not sub or sub.startswith("<"):
                continue
            subsegs[j] = re.sub(
                r"(?<![\w/.\-+@])([A-Za-z][A-Za-z0-9_.@+-]{0,60})"
                r"\((\d[a-z]{0,6})\)", plain_repl, sub)
        segs[i] = "".join(subsegs)
    return "".join(segs)

def decode_numeric_entities(x):
    """Decode numeric character references to literal UTF-8 characters for
    code points >= 128 (a real en dash, NBSP, ...). Numeric references for
    ASCII syntax characters (&#38; &#60; ...) must stay escaped to keep the
    HTML valid; named entities (&lt; &gt; &amp; &quot;) are untouched."""
    def repl(m):
        cp = int(m.group(1), 16) if m.group(1) else int(m.group(2))
        return chr(cp) if cp >= 128 else m.group(0)
    return re.sub(r"&#x([0-9A-Fa-f]+);|&#(\d+);", repl, x)

_INLINE_SO_STUB_RE = re.compile(
    r"<p>\s*See the file (?:(?:[^\s<]*/)?man[0-9a-zA-Z]+/[^\s<]+|[^\s/<]+\.[0-9][a-zA-Z0-9]*)\.\s*</p>\s*"
)


def strip_inline_so_stubs(x):
    """Drop mandoc 'See the file ...' stub paragraphs embedded inside a full
    multi-section page (e.g. zshall(1)'s 15 .so includes). Standalone 1-line
    .so stubs (which have no <h2> sections) are left untouched so validate.py
    still catches them."""
    if "<h2>" not in x:
        return x
    return _INLINE_SO_STUB_RE.sub("", x)


def escape_hugo_shortcodes(x):
    """Escape literal '{{<' and '{{%' sequences so Hugo does not try to parse
    them as shortcodes (e.g. powercom(8)'s '{{<i>minutes</i>,...}')."""
    return re.sub(r"\{\{([<%])", r"&#123;&#123;\1", x)


def normalize_esc_bytes(x):
    """Replace raw ASCII ESC (0x1b) bytes that mandoc occasionally emits for
    roff escape-character glyphs (e.g. ntfsclone(8), ksh93(1)) with a literal
    backslash."""
    return x.replace("\x1b", "\\")


def clean_external_artifacts(x, is_sphinx=False):
    """Unwrap broken relative *.html and file:/// links (e.g. Netpbm makeman,
    groff local doc links) and strip Sphinx C/C++ anchor and linux.die.net URL tails.
    When is_sphinx is True (docutils/reStructuredText roff source), also strip
    empty Sphinx cross-reference tails (' <>') and local anchor tails (' <#...>')."""
    def unwrap_link(m):
        inner = re.sub(r"^\s*<br\s*/?>\s*", "", m.group(1), flags=re.I)
        return inner.strip()

    x = re.sub(
        r'<a\s+href="(?!https?://|/|#|mailto:)[^"]*\.html(?:[^"]*)"[^>]*>(.*?)</a>',
        unwrap_link, x, flags=re.S | re.I,
    )
    x = re.sub(
        r'<a\s+href="file:///[^"]*"[^>]*>(.*?)</a>',
        unwrap_link, x, flags=re.S | re.I,
    )
    x = re.sub(r"[ \t]*&lt;#_CPPv4[^&]*?&gt;", "", x)
    x = re.sub(r"[ \t]*&lt;#c\.[^&]*?&gt;", "", x)
    x = re.sub(r"[ \t]*&lt;#std-[^&]*?&gt;", "", x)
    x = re.sub(r"[ \t]*&lt;https://linux\.die\.net/man/[^&]*?&gt;", "", x)
    if is_sphinx:
        x = re.sub(r"[ \t]+&lt;&gt;", "", x)
        x = re.sub(r"[ \t]+&lt;#[a-z0-9_.-]+&gt;", "", x, flags=re.I)
    return x


_ADMONITION_LABEL_RE = re.compile(
    r"^(?:Warning|Note|Important|Deprecated|Caution|Tip):?$", re.I
)


def _clean_desc_sentence(sent):
    # Strip Sphinx-mangled trailing-dot URL tails like "<https://.../docs/.>"
    # without touching grammatical prose URLs like "at <http://bsonspec.org>."
    sent = re.sub(r"\s*<https?://[^>]+\.>", "", sent)
    sent = re.sub(r"\s+", " ", sent).strip()
    # Trim to first sentence (avoiding abbreviations like e.g. / i.e.)
    sm = re.match(r"(.+?(?<!\be\.g)(?<!\bi\.e)[.!?])(?:\s|$)", sent)
    if sm:
        sent = sm.group(1)
    if len(sent) > 180:
        sent = sent[:177].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    return sent


def _first_non_admonition_p(html_chunk):
    """Return the first <p> text in html_chunk, skipping admonition label+body
    pairs like <p><b>Note:</b></p><p>To pass additional options...</p>."""
    skip_next = False
    for raw in re.findall(r"<p>(.*?)</p>", html_chunk, re.S):
        cand = inline_text(raw)
        if not cand:
            continue
        if _ADMONITION_LABEL_RE.match(cand):
            skip_next = True
            continue
        if skip_next:
            skip_next = False
            continue
        return cand
    return ""


MAX_DESCRIPTION_LEN = 220


def collapse_description(text, name, max_len=MAX_DESCRIPTION_LEN):
    """Keep front-matter and search-index descriptions concise.

    When a NAME line lists many comma-separated aliases and exceeds max_len,
    collapse the alias list to this page's own symbol (preserving upstream
    casing from the alias list when present) followed by the summary. Apply
    a word-boundary fallback cap if the description still exceeds max_len.
    """
    if len(text) <= max_len:
        return text
    if " \u2013 " in text:
        left, right = text.split(" \u2013 ", 1)
        if "," in left and name:
            display_name = name
            name_low = name.lower()
            for tok in left.split(","):
                tok_s = tok.strip()
                if tok_s.lower() == name_low:
                    display_name = tok_s
                    break
            right_s = right.strip()
            text = f"{display_name} \u2013 {right_s}" if right_s else display_name
    if len(text) > max_len:
        cut = text[: max_len - 3]
        if " " in cut:
            trimmed = cut.rsplit(" ", 1)[0]
            if trimmed:
                cut = trimmed
        cut = cut.rstrip(" ,;:-\u2013\u2014")
        text = cut + "..."
    return text


def extract_description(body_html, name):
    m = re.search(r"<h2>\s*NAME\s*</h2>\s*<p>(.*?)</p>", body_html, re.S | re.I)
    if not m:
        m = re.search(r"^\s*<p>(.*?)</p>", body_html, re.S)
    text = inline_text(m.group(1)) if m else ""
    if not text or _ADMONITION_LABEL_RE.match(text):
        # Sphinx/admonition pages may omit NAME or open with <p><b>Warning:</b></p>
        # or SYNOPSIS (<pre><code>); fall back through DESCRIPTION, lead post-</pre>, RETURNS.
        chunks = []
        md = re.search(r"<h2>\s*DESCRIPTION\s*</h2>(.*?)(?:<h2>|$)", body_html, re.S | re.I)
        if md:
            chunks.append(md.group(1))
        lead = re.split(r"<h2>", body_html, maxsplit=1)[0]
        mp = re.search(r"</pre>(.*)$", lead, re.S)
        if mp:
            chunks.append(mp.group(1))
        mr = re.search(r"<h2>\s*RETURNS\s*</h2>(.*?)(?:<h2>|$)", body_html, re.S | re.I)
        if mr:
            chunks.append(mr.group(1))
        for chunk in chunks:
            cand = _first_non_admonition_p(chunk)
            if not cand:
                continue
            sent = _clean_desc_sentence(cand)
            if not sent or _ADMONITION_LABEL_RE.match(sent):
                continue
            if re.match(rf"{re.escape(name)}\b", sent, re.I):
                return collapse_description(sent, name)
            return collapse_description(f"{name} \u2013 {sent}", name)
        return name
    text = re.sub(r"\s*<https?://[^>]+\.>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    mm = re.match(rf"({re.escape(name)})\s+[-\u2013\u2014]{{1,3}}\s*(.*)$", text, re.I)
    if mm:
        tail = mm.group(2).strip()
        text = f"{mm.group(1)} \u2013 {tail}" if tail else f"{mm.group(1)} \u2013"
    elif re.search(r" -{1,3}(?: |$)", text):
        text = re.sub(
            r" -{1,3}(?: |$)",
            lambda m: " \u2013 " if m.group(0).endswith(" ") else " \u2013",
            text,
            count=1,
        )
    # drop a dangling list comma before the dash (upstream man-pages typos,
    # e.g. "printf, ..., vdprintf, – formatted output conversion")
    text = re.sub(r",\s*\u2013", " \u2013", text)
    return collapse_description(text, name)

def url_name(name):
    return re.sub(r"[^A-Za-z0-9_-]+", "-", name).strip("-")

def render(sec, name, known, mode="update"):
    src, main_sec = find_source(sec, name)
    if not src:
        return None, {"spec": f"{sec}:{name}", "status": "missing"}
    roff = read_source(src)
    is_sphinx = bool(re.search(
        r"generated from reStructuredText|Docutils|rst2man|Sphinx",
        roff[:1500], re.I,
    ))
    body = cut_body(run_mandoc(roff))
    body = fix_headings(body)
    body = strip_attrs(body)
    body = synopsis_to_pre(body)
    body = unwrap_html(body)
    body = linkify(body, known)
    body = clean_external_artifacts(body, is_sphinx=is_sphinx)
    body = clean_pre_brs(body)
    body = re.sub(r"<p>\s*</p>", "", body)
    body = re.sub(r"<pre>[ \t]*</pre>", "", body)  # stray empty pre from Tcl/Tk man macros
    body = re.sub(r"<p>(?:\s|<br\s*/?>)+</p>", "", body)  # br-only paragraphs
    body = re.sub(r"<br\s*/?>\s*(<h[23]>)", r"\n\1", body)
    body = re.sub(r"(</pre>)\s*<br\s*/?>", r"\1", body)
    body = fix_pod_heading_leaks(body)
    # drop the Ubuntu packaging version line, keep the license text
    body = re.sub(r"Packaged by Ubuntu \([^)]{0,60}\)\s*(<br\s*/?>\s*)?", "", body)
    body = re.sub(r"<dt>\s*</dt>", "", body)  # empty dt: dd attaches to prior dt
    body = re.sub(r"<dd>\s*</dd>", "", body)  # empty dd: renders as a stray gap
    # trailing line break before a block closer is redundant
    body = re.sub(r"[ \t]*<br\s*/?>[ \t]*(</(?:dd|dt|p|li)>)", r"\1", body)
    # POSIX pages open definition items with a stray <br/>
    body = re.sub(r"(<dd>)\s*<br\s*/?>\s*", r"\1", body)
    # drop empty sections (heading directly followed by another heading, or
    # at the very end), e.g. man-pages 6.x pages with an empty NOTES section
    body = re.sub(r"<h2>[^<]{1,60}</h2>(?=\s*<h2>)", "", body)
    body = re.sub(r"<h2>[^<]{1,60}</h2>\s*$", "", body)
    # <dl> blocks without any <dt> (their empty <dt> was removed above) are
    # continuations of the preceding list: merge their <dd> items into it
    dtless = re.compile(r"</dl>\s*<dl>((?:(?!</?dl)(?!<dt).)*)</dl>", re.S)

    def merge_dtless(m):
        inner = m.group(1).strip()
        return (inner + "</dl>") if inner else "</dl>"

    while True:
        merged = dtless.sub(merge_dtless, body)
        if merged == body:
            break
        body = merged
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    # en dash in the leading NAME line, like the existing pages; drop a
    # dangling list comma before the dash (upstream typos)
    body = re.sub(r"^<h2>NAME</h2>\s*<p>([^<]{1,200}?) -( |(?=</p>))",
                  lambda m: ("<h2>NAME</h2>\n<p>"
                             + m.group(1).rstrip().rstrip(",")
                             + " \u2013" + m.group(2)),
                  body)
    # site convention: drop a leading NAME/DESCRIPTION/SYNOPSIS heading
    body = re.sub(r"^<h2>\s*(NAME|INTRO|INTRODUCTION|DESCRIPTION|SYNOPSIS)\s*</h2>\s*",
                  "", body, flags=re.I)
    body = decode_numeric_entities(body)
    body = normalize_esc_bytes(body)
    body = strip_inline_so_stubs(body)
    body = escape_hugo_shortcodes(body)
    # mdoc .Nd renders an em dash (as &#x2014; before decoding); the leading
    # NAME line uses the site's en dash. Must run after decoding.
    body = fix_name_dash(body)
    base = os.path.basename(src).removesuffix(".gz")
    page_name = re.sub(r"\.[^.]*$", "", base)
    # in update mode the repo's name is canonical even when the source file
    # carries an implementation suffix (sudo.ws.8.gz -> sudo)
    desc = extract_description(body, name if mode == "update" else page_name)
    if mode == "update":
        fm = {"title": f"{name}({sec})", "name": name, "section": sec,
              "letter": name[0].lower(), "url": f"/docs/linux/man/{sec}-{name}/",
              "description": desc}
    else:
        n = url_name(page_name).lower()
        fm = {"title": f"{page_name}({main_sec})", "name": n,
              "section": main_sec, "letter": n[0],
              "url": f"/docs/linux/man/{main_sec}-{n}/", "description": desc}
    return fm, body, {"spec": f"{sec}:{name}", "status": mode,
                      "src": src, "description": desc}

def fix_pod_heading_leaks(x):
    # OpenSSL POD sources occasionally omit the blank line before =head1,
    # causing pod2man to emit raw "=head1 <HEADING>" at the end of <pre><code>.
    return re.sub(r"\n=head1\s+([A-Z][A-Z0-9 _-]{1,40})</code></pre>",
                  r"</code></pre><h2>\1</h2>\n", x)

def fix_name_dash(body):
    """mdoc .Nd and POSIX NAME lines render an em dash; the site's NAME line
    uses an en dash. Handles both a body-leading paragraph (man pages) and
    the paragraph after <h2>NAME</h2> (POSIX pages start with PROLOG).
    Call after decode_numeric_entities()."""
    first_p = re.match(r"^<p>.*?</p>", body, re.S)
    if first_p and "\u2014" in first_p.group(0):
        return body.replace("\u2014", "\u2013", 1)
    name_p = re.search(r"<h2>\s*NAME\s*</h2>\s*<p>.*?</p>", body, re.S | re.I)
    if name_p and "\u2014" in name_p.group(0):
        fixed = name_p.group(0).replace("\u2014", "\u2013", 1)
        return body.replace(name_p.group(0), fixed, 1)
    return body

def write_page(outdir, fm, body):
    d = os.path.join(outdir, fm["section"], fm["letter"])
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, fm["name"] + ".md")
    lines = ["---"]
    for k, v in fm.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines += ["---", "", body, ""]
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return p

_WORKER_KNOWN = None
_WORKER_OUTDIR = None


def _init_worker(known, outdir, man_root):
    global _WORKER_KNOWN, _WORKER_OUTDIR, MAN_ROOT
    _WORKER_KNOWN = known
    _WORKER_OUTDIR = outdir
    MAN_ROOT = man_root


def _process_task(item):
    sec, name, mode = item
    spec = f"{sec}:{name}"
    try:
        r = render(sec, name, _WORKER_KNOWN, mode)
        if r[0] is None:
            return r[1], False
        fm, body, report = r
        path = write_page(_WORKER_OUTDIR, fm, body)
        report["path"] = path
        return report, True
    except Exception as exc:
        return {
            "spec": spec,
            "status": "error",
            "mode": mode,
            "error": f"{type(exc).__name__}: {exc}",
        }, False


def run_batch(tasks, outdir, known, workers=1, quiet=False):
    """Convert a list of (sec, name, mode) tasks and write report.jsonl."""
    os.makedirs(outdir, exist_ok=True)
    workers = max(1, workers)
    n_ok = 0
    report_path = os.path.join(outdir, "report.jsonl")
    with open(report_path, "w", encoding="utf-8") as rep:
        if workers == 1:
            _init_worker(known, outdir, MAN_ROOT)
            results = (_process_task(t) for t in tasks)
            for report, ok in results:
                rep.write(json.dumps(report, ensure_ascii=False) + "\n")
                if ok:
                    n_ok += 1
                    if not quiet:
                        print(f"{report['status']:8s} {report['spec']:12s} <- {report['src']}")
        else:
            with ProcessPoolExecutor(
                max_workers=workers,
                initializer=_init_worker,
                initargs=(known, outdir, MAN_ROOT),
            ) as ex:
                for report, ok in ex.map(_process_task, tasks):
                    rep.write(json.dumps(report, ensure_ascii=False) + "\n")
                    if ok:
                        n_ok += 1
                        if not quiet:
                            print(f"{report['status']:8s} {report['spec']:12s} <- {report['src']}")
    if not quiet:
        print(f"converted {n_ok} pages -> {outdir}")
    return n_ok


def main():
    ap = argparse.ArgumentParser(
        description="Convert Ubuntu man pages into systutorials.com man-src format.")
    ap.add_argument("batch_file", help="File of '<section>:<name> [add]' lines")
    ap.add_argument("outdir", help="Output directory for rendered markdown and report.jsonl")
    ap.add_argument("manifest", help="Path to man-src/manifest.jsonl")
    ap.add_argument("--workers", type=int, default=1,
                    help="Parallel mandoc worker processes (default: 1)")
    ap.add_argument("--quiet", action="store_true",
                    help="Suppress per-page progress lines")
    args = ap.parse_args()

    known = load_known_pages(args.manifest)
    tasks = []
    with open(args.batch_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            spec, mode = (line.split() + ["update"])[:2]
            sec, name = spec.split(":", 1)
            tasks.append((sec, name, mode))

    run_batch(tasks, args.outdir, known, workers=args.workers, quiet=args.quiet)

if __name__ == "__main__":
    main()
