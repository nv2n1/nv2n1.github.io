#!/usr/bin/env python3
"""Post-deploy live site guardrail suite for https://www.systutorials.com/.

Verifies SEO metadata, feeds, sitemaps, dynamic index counts, Google Programmable Search,
man-page formatting, 404 legacy redirects, and EthicalAds placement/fallback guardrails
(on both desktop and mobile user agents) against the live site (or a local --base-url).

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

MOBILE_UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
)

AD_SLOT_RE = re.compile(
    r'<ins\s+[^>]*class=["\']?adsbygoogle[^"\'>]*(?:["\']|\s)[^>]*>',
    re.I,
)
STATIC_ADSENSE_SCRIPT_RE = re.compile(r'<script[^>]+adsbygoogle\.js', re.I)
EA_SLOT_RE = re.compile(
    r'<div\s+[^>]*data-ea-publisher=["\']?systutorialscom["\']?[^>]*>',
    re.I,
)
ATTR_ID_RE = re.compile(r'\bid=["\']?([a-z0-9-]+)["\']?', re.I)
ATTR_EA_TYPE_RE = re.compile(r'data-ea-type=["\']?([a-z0-9-]+)["\']?', re.I)
ATTR_CLASS_RE = re.compile(r'\bclass=(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', re.I)
ATTR_FALLBACK_RE = re.compile(r'data-adsense-fallback=["\']?(\d+)["\']?', re.I)
VIEWPORT_META_RE = re.compile(r'<meta\s+name=["\']?viewport["\']?', re.I)
JSONLD_RE = re.compile(
    r'<script\s+type=["\']?application/ld\+json["\']?>(.*?)</script>',
    re.S | re.I,
)
META_DESC_RE = re.compile(
    r'<meta\s+name=["\']?description["\']?\s+content=["\']([^"\']*)["\']',
    re.I,
)


def fetch(url, timeout=15, user_agent="SysTutorials-Guardrail/1.0"):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": user_agent},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def extract_ads(html):
    """Return any static AdSense <ins class="adsbygoogle"> tags (should be empty)."""
    return AD_SLOT_RE.findall(html)


def extract_static_adsense_scripts(html):
    """Return any static AdSense <script ... adsbygoogle.js> tags (should be empty)."""
    return STATIC_ADSENSE_SCRIPT_RE.findall(html)


def extract_ea_ads(html):
    """Return list of (id, ea_type, classes) for EthicalAds placements."""
    ads = []
    for m in EA_SLOT_RE.finditer(html):
        tag = m.group(0)
        im = ATTR_ID_RE.search(tag)
        tm = ATTR_EA_TYPE_RE.search(tag)
        cm = ATTR_CLASS_RE.search(tag)
        classes = ""
        if cm:
            classes = cm.group(1) or cm.group(2) or cm.group(3) or ""
        ads.append((im.group(1) if im else "", tm.group(1) if tm else "", classes))
    return ads


def extract_fallbacks(html):
    return ATTR_FALLBACK_RE.findall(html)


def extract_jsonld(html):
    objs = []
    for m in JSONLD_RE.finditer(html):
        objs.append(json.loads(m.group(1)))
    return objs


def assert_ad_free(html, path):
    assert extract_ea_ads(html) == [], f"{path} expected 0 EthicalAds units"
    assert extract_ads(html) == [], f"{path} expected 0 static AdSense <ins> tags"
    assert extract_static_adsense_scripts(html) == [], f"{path} expected 0 static adsbygoogle.js <script> tags"


def assert_single_ea(html, path, expected_id, expected_fallback):
    assert extract_ads(html) == [], f"{path} should have 0 static AdSense <ins> tags"
    assert extract_static_adsense_scripts(html) == [], f"{path} should have 0 static adsbygoogle.js <script> tags"
    ea = extract_ea_ads(html)
    assert len(ea) == 1, f"{path} expected 1 EthicalAds unit, got {ea}"
    ad_id, ea_type, classes = ea[0]
    assert ad_id == expected_id, f"{path} expected id={expected_id!r}, got {ad_id!r}"
    assert ea_type == "image", f"{path} expected data-ea-type='image', got {ea_type!r}"
    for cls in ("horizontal", "adaptive", "flat"):
        assert cls in classes.split(), f"{path} missing class {cls!r} in {classes!r}"
    fbs = extract_fallbacks(html)
    assert fbs == [expected_fallback], f"{path} expected fallback [{expected_fallback}], got {fbs}"
    assert html.count("ethicalads.min.js") == 1, f"{path} expected 1 ethicalads.min.js tag"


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

    def get(self, path, expected_status=200, user_agent=None):
        kw = {}
        if user_agent:
            kw["user_agent"] = user_agent
        status, body = fetch(f"{self.base}{path}", **kw)
        assert status == expected_status, f"{path} returned HTTP {status}, expected {expected_status}"
        return body

    def _is_local_base(self):
        return "127.0.0.1" in self.base or "localhost" in self.base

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
            assert_single_ea(html, "/", "home-top", "7135370395")
            assert "fundingchoicesmessages.google.com" not in html and "__h82AlnkH6D91__" not in html, "ad-recovery should be removed"
            return "nav, CSS, icon, JSON-LD, home-top EthicalAds"

        def test_css():
            css = self.get("/css/site.css?v=7")
            norm = css.replace(" ", "")
            assert ".chroma" in css and "prefers-color-scheme:dark" in norm, "missing chroma or dark mode"
            assert "--ea-bgcolor" in css, "missing EthicalAds CSS custom properties"
            assert "ad-slot-adsense" in css, "missing fallback ad-slot-adsense CSS"
            assert "min-height:172px" in norm, "missing mobile CLS min-height: 172px"
            assert "min-height:156px" in norm, "missing desktop CLS min-height: 156px"
            return f"{len(css)} bytes, CLS reservations present"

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
            assert_single_ea(s, "/search/", "search-top", "7135370395")
            assert "ethicalads.wait" in s and "ad-slot-adsense" in s, "/search/ missing ad-init fallback loader"

            not_found = self.get("/this-page-should-404-guardrail/", expected_status=404)
            # Local python3 -m http.server returns its built-in 404 body rather
            # than Hugo's 404.html; validate Hugo's rendered /404.html when local.
            if self._is_local_base():
                not_found = self.get("/404.html", expected_status=200)
            assert "<h1" in not_found, "404 missing <h1>"
            assert re.search(r'name=["\']?robots["\']?\s+content=["\']?noindex', not_found, re.I), "404 missing noindex"
            assert 'action="/search/"' in not_found or "action=/search/" in not_found, "404 missing whole-site search"
            assert_ad_free(not_found, "/404.html")
            assert "ethicalads.min.js" not in not_found, "404 should skip ethicalads.min.js"
            assert "data-adsense-fallback" not in not_found, "404 should skip ad-init script"
            for pat in ("qa|p", "topic", "=([a-zA-Z0-9])"):
                assert pat in not_found, f"404 missing legacy redirect pattern {pat!r}"
            assert "linux-systems-admin-academy" in not_found and "privacy-policy" in not_found, "404 missing legacy aliases"
            return "search=search-top, 404=ad-free & gated"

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

        # 5. EthicalAds Placement & Density Guardrails
        def test_ads_short():
            for path in ("/docs/linux/man/1-whoami/",):
                assert_ad_free(self.get(path), path)
            return "0 ads on short man (<150w)"

        def test_ads_posts_and_man():
            man_paths = (
                "/docs/linux/man/1-uname/",
                "/docs/linux/man/1-chown/",
                "/docs/linux/man/3-packet-transport-tcp/",
                "/docs/linux/man/1-bc/",
            )
            for path in man_paths:
                html = self.get(path)
                assert_single_ea(html, path, "man-top", "4315544630")
                assert html.find("man-top") < html.find("<h2"), f"{path} man-top should appear before body headings"

            post_paths = (
                "/crypto-futures-vs-perpetuals-key-differences-explained/",
                "/3-ways-of-odt-to-txt-file-conversion-in-command-line-in-linux/",
                "/setting-up-ecryptfs-in-linux/",
                "/claude-code-vs-opencode-vs-claude-desktop-vs-google-antigravity/",
                "/mrcc-a-distributed-c-compiler-system-on-mapreduce/",
            )
            for path in post_paths:
                html = self.get(path)
                assert_single_ea(html, path, "post-top", "4315544630")
                first_ad_pos = html.find("post-top")
                assert html[:first_ad_pos].count("<blockquote") == html[:first_ad_pos].count("</blockquote"), (
                    f"{path} post-top injected inside blockquote"
                )
                header_end = html.find("</header>", html.find("post-header"))
                assert header_end != -1 and first_ad_pos > header_end, f"{path} post-top should follow post-header"

            cmp_html = self.get("/claude-code-vs-opencode-vs-claude-desktop-vs-google-antigravity/")
            dm = META_DESC_RE.search(cmp_html)
            assert dm and "In late 2025" in dm.group(1), "missing .Summary meta description"
            lds = extract_jsonld(cmp_html)
            types = [g.get("@type") for o in lds for g in o.get("@graph", [])]
            assert "TechArticle" in types and "BreadcrumbList" in types, f"missing JSON-LD types: {types}"

            mig = self.get("/migrate-wordpress-to-github-pages/")
            assert "class=chroma" in mig or 'class="chroma"' in mig, "missing Chroma highlight classes"
            return "1 *-top EthicalAds unit above content on all tested posts & man pages"

        def test_ads_bbeditor():
            bb = self.get("/tools/bbeditor/")
            assert_single_ea(bb, "/tools/bbeditor/", "bbeditor-top", "4712122667")
            ad_pos = bb.find("bbeditor-top")
            ta_m = re.search(r'<textarea\s+id=["\']?editor["\']?', bb, re.I)
            assert ta_m and ad_pos < ta_m.start(), "bbeditor-top should appear before #editor textarea"
            return "1 bbeditor-top unit above #editor textarea"

        def test_ads_indexes_and_hubs():
            expected = (
                ("/", "home-top"),
                ("/search/", "search-top"),
                ("/archive/", "archive-top"),
                ("/archive/2026/", "archive-year-top"),
                ("/authors/", "authors-top"),
                ("/categories/", "categories-top"),
                ("/docs/linux/man/", "man-landing-top"),
                ("/linux-systems-administration-academy/", "hub-top"),
                ("/category/programming-languages/", "category-top"),
                ("/author/zma/", "author-top"),
            )
            for path, ad_id in expected:
                html = self.get(path)
                assert_single_ea(html, path, ad_id, "7135370395")

            ad_free_paths = (
                "/archive/2025/",
                "/archive/2021/",
                "/author/danielliu/",
                "/category/blockchain-fundamentals/",
                "/about/",
                "/privacy-policy/",
            )
            for path in ad_free_paths:
                assert_ad_free(self.get(path), path)

            ads_txt = self.get("/ads.txt")
            assert "pub-5988258742963952" in ads_txt, "/ads.txt missing publisher ID"
            privacy = self.get("/privacy-policy/")
            assert "EthicalAds" in privacy and "AdSense" in privacy, "/privacy-policy/ missing EthicalAds/AdSense disclosure"
            return "all *-top IDs, <10-post exclusions, ads.txt, privacy-policy verified"

        def test_mobile_loading():
            mobile_targets = (
                ("/", "home-top", "7135370395"),
                ("/setting-up-ecryptfs-in-linux/", "post-top", "4315544630"),
                ("/docs/linux/man/1-ls/", "man-top", "4315544630"),
                ("/tools/bbeditor/", "bbeditor-top", "4712122667"),
            )
            for path, ad_id, fb_slot in mobile_targets:
                html = self.get(path, user_agent=MOBILE_UA)
                assert VIEWPORT_META_RE.search(html), f"{path} missing viewport meta tag"
                assert "/css/site.css?v=7" in html, f"{path} missing /css/site.css?v=7"
                assert_single_ea(html, path, ad_id, fb_slot)
            return "viewport, CSS v7, single EthicalAds unit verified with mobile UA"

        self.check("Home page & base assets", test_home)
        self.check("Shared stylesheet & dark mode", test_css)
        self.check("Atom feed (/feed.xml)", test_feed)
        self.check("Feed redirect (/feed/)", test_feed_redirect)
        self.check("Sitemap & robots.txt", test_sitemap_and_robots)
        self.check("Dynamic indexes & content cleanup", test_indexes)
        self.check("Search & 404 guardrails", test_search_and_404)
        self.check("Man pages formatting & descriptions", test_man_pages)
        self.check("Ads: short pages (0 ads)", test_ads_short)
        self.check("Ads: posts & man pages (1 *-top above body)", test_ads_posts_and_man)
        self.check("Ads: BBCode editor (1 bbeditor-top)", test_ads_bbeditor)
        self.check("Ads: indexes, hubs & ad-free pages", test_ads_indexes_and_hubs)
        self.check("Mobile viewport & ad loading", test_mobile_loading)

        print(f"\nSummary: {self.passed} passed, {self.failed} failed")
        return 0 if self.failed == 0 else 1


def main():
    parser = argparse.ArgumentParser(description="Verify live SysTutorials deployment.")
    parser.add_argument("--base-url", default="https://www.systutorials.com", help="Base URL to test")
    args = parser.parse_args()
    sys.exit(GuardrailRunner(args.base_url).run_all())


if __name__ == "__main__":
    main()
