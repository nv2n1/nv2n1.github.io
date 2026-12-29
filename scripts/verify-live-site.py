#!/usr/bin/env python3
"""Post-deploy live site guardrail suite for https://www.systutorials.com/.

Verifies SEO metadata, feeds, sitemaps, dynamic index counts, Google Programmable Search,
man-page formatting, 404 legacy redirects, and AdSense slot placement/density
against the live site (or a local/staging --base-url).

Usage:
    python3 scripts/verify-live-site.py
    python3 scripts/verify-live-site.py --base-url http://localhost:1313
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

AD_SLOT_RE = re.compile(
    r'<ins\s+[^>]*class=["\']?adsbygoogle[^"\'>]*(?:["\']|\s)[^>]*>',
    re.I,
)
ATTR_SLOT_RE = re.compile(r'data-ad-slot=["\']?(\d+)["\']?', re.I)
ATTR_FMT_RE = re.compile(r'data-ad-format=["\']?([a-z]+)["\']?', re.I)
JSONLD_RE = re.compile(
    r'<script\s+type=["\']?application/ld\+json["\']?>(.*?)</script>',
    re.S | re.I,
)
META_DESC_RE = re.compile(
    r'<meta\s+name=["\']?description["\']?\s+content=["\']([^"\']*)["\']',
    re.I,
)


def fetch(url, timeout=15):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "SysTutorials-Guardrail/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def extract_ads(html):
    ads = []
    for m in AD_SLOT_RE.finditer(html):
        tag = m.group(0)
        sm = ATTR_SLOT_RE.search(tag)
        fm = ATTR_FMT_RE.search(tag)
        ads.append((sm.group(1) if sm else "", fm.group(1) if fm else ""))
    return ads


def extract_jsonld(html):
    objs = []
    for m in JSONLD_RE.finditer(html):
        objs.append(json.loads(m.group(1)))
    return objs


class GuardrailRunner:
    def __init__(self, base_url):
        self.base = base_url.rstrip("/")
        self.passed = 0
        self.failed = 0

    def check(self, name, fn):
        try:
            detail = fn()
            self.passed += 1
            suffix = f" ({detail})" if detail else ""
            print(f"[PASS] {name}{suffix}")
        except AssertionError as e:
            self.failed += 1
            print(f"[FAIL] {name}: {e}")
        except Exception as e:
            self.failed += 1
            print(f"[FAIL] {name}: {type(e).__name__}: {e}")

    def get(self, path, expected_status=200):
        status, body = fetch(f"{self.base}{path}")
        assert status == expected_status, f"{path} returned HTTP {status}, expected {expected_status}"
        return body

    def run_all(self):
        # 1. Home, CSS, Feed, Sitemap, Robots
        def test_home():
            html = self.get("/")
            for label in ("Recent", "Categories", "Archive", "Linux Manual Pages", "Search"):
                assert label in html, f"missing nav link {label}"
            assert re.search(r'<link\s+rel=["\']?icon["\']?', html, re.I), "missing favicon link"
            assert re.search(r'application/atom\+xml', html, re.I), "missing Atom autodiscovery"
            assert re.search(r'/css/site\.css\?v=\d+', html), "missing /css/site.css"
            lds = extract_jsonld(html)
            assert any(o.get("@type") == "WebSite" for o in lds), "missing WebSite JSON-LD"
            assert extract_ads(html) == [("7135370395", "auto")], f"home page expected [('7135370395','auto')], got {extract_ads(html)}"
            assert "fundingchoicesmessages.google.com" not in html and "__h82AlnkH6D91__" not in html, "ad-recovery should be removed"
            return "nav, CSS, icon, JSON-LD, 1 eager hub auto ad"

        def test_css():
            css = self.get("/css/site.css?v=5")
            assert ".chroma" in css and "prefers-color-scheme:dark" in css.replace(" ", "") or "prefers-color-scheme: dark" in css, "missing chroma or dark mode"
            assert "Advertisement" in css, "missing Advertisement label style"
            return f"{len(css)} bytes"

        def test_feed():
            xml_txt = self.get("/feed.xml")
            assert xml_txt.lstrip().startswith("<?xml "), f"bad XML declaration: {xml_txt[:40]!r}"
            root = ET.fromstring(xml_txt)
            entries = root.findall("{http://www.w3.org/2005/Atom}entry")
            assert len(entries) == 25, f"expected 25 Atom entries, got {len(entries)}"
            return "25 valid Atom entries"

        def test_feed_redirect():
            html = self.get("/feed/")
            assert "/feed.xml" in html, "/feed/ missing redirect target /feed.xml"

        def test_sitemap_and_robots():
            sm = self.get("/sitemap.xml")
            root = ET.fromstring(sm)
            locs = [el.text for el in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
            assert len(locs) >= 2, f"expected >=2 child sitemaps, got {len(locs)}"
            rb = self.get("/robots.txt")
            assert "Sitemap:" in rb, "robots.txt missing Sitemap directive"
            return f"{len(locs)} child sitemaps"

        # 2. Dynamic Indexes & Content Fixes
        def test_indexes():
            cat = self.get("/categories/")
            assert "<h1" in cat and "Blockchain Fundamentals" in cat
            auth = self.get("/authors/")
            assert "<h1" in auth and "Eric Ma" in auth
            arch = self.get("/archive/")
            assert "<h1" in arch and "/archive/2026/" in arch
            y2026 = self.get("/archive/2026/")
            assert "<h1" in y2026
            lmp = self.get("/linux-manual-pages/")
            assert "<h1" in lmp and "{: .button}" not in lmp, "literal Kramdown {: .button} found"
            self.get("/man-heading-cleanup/", expected_status=404)
            return "dynamic indexes + clean content"

        # 3. Search & 404 Guardrails
        def test_search_and_404():
            s = self.get("/search/")
            assert re.search(r'name=["\']?robots["\']?\s+content=["\']?noindex', s, re.I), "/search/ missing noindex"
            assert "cse.google.com/cse.js" in s, "/search/ missing Google Programmable Search"
            assert "collapseIfUnfilled" not in s, "/search/ should skip ad-init script"

            not_found = self.get("/this-page-should-404-guardrail/", expected_status=404)
            assert "<h1" in not_found, "404 missing <h1>"
            assert re.search(r'name=["\']?robots["\']?\s+content=["\']?noindex', not_found, re.I), "404 missing noindex"
            assert 'action="/search/"' in not_found or "action=/search/" in not_found, "404 missing whole-site search"
            assert "collapseIfUnfilled" not in not_found, "404 should skip ad-init script"
            for pat in ("qa|p", "topic", "=([a-zA-Z0-9])"):
                assert pat in not_found, f"404 missing legacy redirect pattern {pat!r}"
            assert "linux-systems-admin-academy" in not_found and "privacy-policy" in not_found, "404 missing legacy aliases"
            return "noindex, ad-gating, legacy rescues"

        # 4. Man Pages Formatting & Descriptions
        def test_man_pages():
            sec1 = self.get("/docs/linux/man/1/")
            assert "man-letter-nav" in sec1, "section 1 missing letter jump bar"
            ls_html = self.get("/docs/linux/man/1-ls/")
            assert ",OPTION/" not in ls_html, "1-ls still has ,OPTION/ artifact"
            assert "--all" in ls_html and "--block-size=M" in ls_html, "1-ls missing ASCII -- flags"
            assert "&#8211;all" not in ls_html and "&#8211;block-size" not in ls_html, "1-ls has en-dash flag"
            reg = self.get("/docs/linux/man/9-register_filesystem/")
            dm = META_DESC_RE.search(reg)
            assert dm and len(dm.group(1).strip()) > 10, "9-register_filesystem missing meta description"
            return "letter nav, ASCII flags, meta descriptions"

        # 5. Ad Placement & Density Guardrails
        def test_ads_short():
            for path in ("/docs/linux/man/1-whoami/",):
                ads = extract_ads(self.get(path))
                assert ads == [], f"{path} expected 0 ads, got {ads}"
            return "0 ads on short man (<150w)"

        def test_ads_compact():
            man_ads = extract_ads(self.get("/docs/linux/man/1-uname/"))
            assert man_ads == [("9514121721", "auto")], f"1-uname expected [('9514121721','auto')], got {man_ads}"
            post_ads = extract_ads(self.get("/crypto-futures-vs-perpetuals-key-differences-explained/"))
            assert post_ads == [("3544342269", "auto")], f"compact post expected [('3544342269','auto')], got {post_ads}"
            return "1 eager compact auto ad (man=9514121721, post=3544342269)"

        def test_ads_medium():
            for path in ("/3-ways-of-odt-to-txt-file-conversion-in-command-line-in-linux/", "/docs/linux/man/1-chown/"):
                html = self.get(path)
                ads = extract_ads(html)
                assert 1 <= len(ads) <= 2, f"{path} expected 1-2 ads, got {ads}"
                assert all(fmt == "auto" for _, fmt in ads), f"{path} expected all auto, got {ads}"
                if any(slot == "3544342269" for slot, _ in ads):
                    assert "ad-lazy" in html.split("3544342269")[0].split("<ins")[-1], f"{path} slotBottom should be lazy"
            tcp = self.get("/docs/linux/man/3-packet-transport-tcp/")
            tcp_ads = extract_ads(tcp)
            assert len(tcp_ads) == 2, f"3-packet-transport-tcp expected 2 ads, got {tcp_ads}"
            assert all(fmt == "auto" for _, fmt in tcp_ads), f"3-packet-transport-tcp expected all auto, got {tcp_ads}"
            return "<=2 auto ads (incl. 3-packet-transport-tcp)"

        def test_ads_long_posts():
            ecrypt = self.get("/setting-up-ecryptfs-in-linux/")
            ads = extract_ads(ecrypt)
            assert len(ads) == 3, f"setting-up-ecryptfs-in-linux expected 3 ads, got {ads}"
            assert all(fmt == "auto" for _, fmt in ads), f"expected all auto on long post, got {ads}"
            assert "ad-lazy" in ecrypt.split("3544342269")[0].split("<ins")[-1], "long post slotBottom should be lazy"
            assert "MutationObserver" in ecrypt and "800px 0px" in ecrypt, "missing updated ad-init"

            cmp_html = self.get("/claude-code-vs-opencode-vs-claude-desktop-vs-google-antigravity/")
            cmp_ads = extract_ads(cmp_html)
            assert 1 <= len(cmp_ads) <= 3, f"comparison post expected <=3 ads, got {cmp_ads}"
            assert all(fmt == "auto" for _, fmt in cmp_ads), f"expected auto on long post, got {cmp_ads}"
            dm = META_DESC_RE.search(cmp_html)
            assert dm and "In late 2025" in dm.group(1), "missing .Summary meta description"
            lds = extract_jsonld(cmp_html)
            types = [g.get("@type") for o in lds for g in o.get("@graph", [])]
            assert "TechArticle" in types and "BreadcrumbList" in types, f"missing JSON-LD types: {types}"

            mig = self.get("/migrate-wordpress-to-github-pages/")
            assert "class=chroma" in mig or 'class="chroma"' in mig, "missing Chroma highlight classes"

            mrcc = self.get("/mrcc-a-distributed-c-compiler-system-on-mapreduce/")
            mrcc_ads = extract_ads(mrcc)
            assert len(mrcc_ads) == 3, f"mrcc (h3-only long post) expected 3 ads, got {mrcc_ads}"
            assert all(fmt == "auto" for _, fmt in mrcc_ads), f"expected all auto on mrcc, got {mrcc_ads}"
            first_ad_pos = mrcc.find("data-ad-slot")
            assert mrcc[:first_ad_pos].count("<blockquote") == mrcc[:first_ad_pos].count("</blockquote"), "mrcc top ad injected inside blockquote"

            bc = self.get("/docs/linux/man/1-bc/")
            bc_ads = extract_ads(bc)
            assert len(bc_ads) == 3, f"1-bc expected 3 ads, got {bc_ads}"
            assert all(fmt == "auto" for _, fmt in bc_ads), f"expected all auto on 1-bc, got {bc_ads}"
            mid_pos = bc.find("5987558224")
            env_pos = bc.find("ENVIRONMENT VARIABLES")
            assert mid_pos != -1 and env_pos != -1 and mid_pos < env_pos, "1-bc mid ad should appear before ENVIRONMENT VARIABLES"
            return "3 auto ads (incl. h3-only mrcc, 1-bc), JSON-LD, Chroma, ad-init"

        def test_ads_bbeditor():
            bb = self.get("/tools/bbeditor/")
            ads = extract_ads(bb)
            assert ads == [("4712122667", "auto"), ("8448452066", "auto")], f"bbeditor ads mismatch: {ads}"
            assert bb.count("adsbygoogle.js") == 1, f"expected 1 adsbygoogle.js tag, got {bb.count('adsbygoogle.js')}"
            return "2 auto ads, 1 script tag"

        def test_ads_hubs():
            for path in ("/", "/archive/", "/docs/linux/man/", "/linux-systems-administration-academy/", "/category/programming-languages/"):
                html = self.get(path)
                ads = extract_ads(html)
                assert ads == [("7135370395", "auto")], f"{path} expected hub-bottom-1 auto, got {ads}"
                assert "ad-lazy" not in html.split("7135370395")[0].split("<ins")[-1], f"{path} hub ad should be eager"
            for path in ("/category/blockchain-fundamentals/", "/about/"):
                ads = extract_ads(self.get(path))
                assert ads == [], f"{path} expected 0 ads, got {ads}"
            return "hubs/home/archive=7135370395 eager auto, small-cat/about=0"

        self.check("Home page & base assets", test_home)
        self.check("Shared stylesheet & dark mode", test_css)
        self.check("Atom feed (/feed.xml)", test_feed)
        self.check("Feed redirect (/feed/)", test_feed_redirect)
        self.check("Sitemap & robots.txt", test_sitemap_and_robots)
        self.check("Dynamic indexes & content cleanup", test_indexes)
        self.check("Search & 404 guardrails", test_search_and_404)
        self.check("Man pages formatting & descriptions", test_man_pages)
        self.check("Ads: short pages (0 ads)", test_ads_short)
        self.check("Ads: compact pages (1 ad)", test_ads_compact)
        self.check("Ads: medium pages (<=2, auto)", test_ads_medium)
        self.check("Ads: long posts (<=3, auto, JSON-LD)", test_ads_long_posts)
        self.check("Ads: BBCode editor (2 auto)", test_ads_bbeditor)
        self.check("Ads: hubs & ad-free pages", test_ads_hubs)

        print(f"\nSummary: {self.passed} passed, {self.failed} failed")
        return 0 if self.failed == 0 else 1


def main():
    parser = argparse.ArgumentParser(description="Verify live SysTutorials deployment.")
    parser.add_argument("--base-url", default="https://www.systutorials.com", help="Base URL to test")
    args = parser.parse_args()
    sys.exit(GuardrailRunner(args.base_url).run_all())


if __name__ == "__main__":
    main()
