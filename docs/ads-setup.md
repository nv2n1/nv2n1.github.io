# AdSense Arrangement and Parameters

Reference for the Google AdSense setup across `www.systutorials.com` (`ca-pub-5988258742963952`).

---

## 1. Ad Units Inventory

| Slot ID | AdSense Name & Label | Format | Loading | Surface |
|---|---|---|---|---|
| `4315544630` | `above-the-fold-1` | `auto` | Eager | Intro position on `medium` & `long` blog posts and man pages |
| `5987558224` | `in-the-content-1` | `auto` | Lazy | Mid-content (~45% text) on `long` blog posts and man pages |
| `3544342269` | `after-the-content-1` | `auto` | Eager (`compact`) / Lazy (`medium` & `long`) | Intro/after content on `compact` blog posts; after content on `medium` & `long` blog posts and man pages |
| `9514121721` | `man-compact-bottom` | `auto` | Eager | Intro/after content on `compact` (`150–299` word) man pages |
| `4712122667` | `bb-code-editor-1` | `auto` | Eager | Directly below the editor textarea on `/tools/bbeditor/` |
| `8448452066` | `bb-code-editor-2` | `auto` | Lazy | Below *Basic Grammar* on `/tools/bbeditor/` |
| `7135370395` | `hub-bottom-1` | `auto` | Eager | Upper content on `/`, `/archive/`, `/docs/linux/man/`, Academy/Path/Hub pages, and Category/Author pages (`>= 10` posts) |

All ad units across the site use `data-ad-format="auto"` and `data-full-width-responsive="true"` to maximize AdSense fill rate on both desktop and mobile. Auto Ads in the AdSense console is configured for **link intent only** (no in-page banner Auto Ads).

---

## 2. Page-Length Classification

Length tags are generated at CI build time (`.github/workflows/pages.yml`) into gitignored JSON files under `data/`:

- **Blog posts** (`scripts/gen-post-page-length.py` → `data/post-page-length.json`):
  - `short`: `< 150` body words → **0 ads**
  - `compact`: `150–299` body words → **1 eager ad** (`3544342269`, near intro or after content)
  - `medium`: `300–799` body words → **≤ 2 ads**
  - `long`: `>= 800` body words → **≤ 3 ads**
- **Linux man pages** (`scripts/gen-man-page-length.py` → `data/man-page-length.json`):
  - `short`: `< 150` body words → **0 ads**
  - `compact`: `150–299` body words → **1 eager ad** (`9514121721`, near intro/SYNOPSIS or after content)
  - `medium`: `300–799` body words → **≤ 2 ads**
  - `long`: `>= 800` body words → **≤ 3 ads**

---

## 3. Placement & Clearance Rules (`layouts/partials/ad-content.html`)

### Parameters Passed by Callers
- **Blog posts** (`layouts/posts/single.html`):
  `slotTop="4315544630"`, `slotMid="5987558224"`, `slotBottom="3544342269"`, `format="auto"`, `intro="paragraphs"`
- **Man pages** (`layouts/man/single.html`):
  `slotTop="4315544630"`, `slotMid="5987558224"`, `slotBottom="3544342269"`, `slotCompact="9514121721"`, `format="auto"`, `intro="synopsis"`

### Cut & Spacing Thresholds
| Rule | Value | Purpose |
|---|---|---|
| `$maxShare` | `50%` of visible text | `slotTop` must sit in the top half of the page |
| Intro (`synopsis`) | After `SYNOPSIS` (min `30` chars), else before `SYNOPSIS`, else after section 1/2 (`150` chars), else between first 2 `<pre>` blocks | Places `slotTop` cleanly on man pages |
| Intro (`paragraphs`, `long` posts) | Before first `<h2>` (or `<h3>` if no early `<h2>`) if `>= 120` visible chars and `<= 25%` of text | Keeps `slotTop` above the fold while preventing tables/lists from pushing it into `slotMid` |
| Intro (`paragraphs`, fallback) | After 1st top-level `</p>` (`<= 75%` of text; or 2nd if `< 100` visible chars and `<= 50%` of text), skipping `</p>` inside `<blockquote>`, lists, tables, `<details>`, or `<pre>` | Higher blog intro placement without injecting slots inside container elements |
| `$minGap` (mid-content) | `900` visible chars on both sides, capped at `<= 75%` of text | Picks the break nearest `45%` of text within `[$cut1 + 900, min(75%, end - 900)]`: prefers `<h2>`, falls back to `<h3>`, then top-level `</p>` |
| `$minBottomGap` | `800` chars (`medium`) / `400` chars (`long`) | Prevents `slotBottom` from stacking right after `slotTop` (`$skipBottom` check) |

---

## 4. Per-Surface Max Ad Caps

| Surface | Max Ads | Template |
|---|---|---|
| `/search/`, `/404.html`, `/about/`, `/contact/`, `/privacy-policy/`, `/license/`, `/authors/`, `/categories/` | **0** | `layouts/_default/*.html` |
| Small categories (`< 10` posts) | **0** | `layouts/_default/term.html` |
| Short posts & short man pages (`< 150w`) | **0** | `layouts/partials/ad-content.html` |
| Compact posts & compact man pages (`150–299w`) | **1** (eager) | `layouts/partials/ad-content.html` |
| Home (`/`), `/archive/`, `/docs/linux/man/`, Academy/Path/Hub pages, Categories & Authors (`>= 10` posts) | **1** (eager) | `index.html`, `archive.html`, `man-landing.html`, `_default/single.html`, `_default/term.html` |
| `/tools/bbeditor/` | **2** | `content/tools/bbeditor.md` |
| Medium posts & medium man pages (`300–799w`) | **≤ 2** | `layouts/partials/ad-content.html` |
| Long posts & long man pages (`800+w`) | **≤ 3** | `layouts/partials/ad-content.html` |

---

## 5. Loading, CLS & Utility Gating

- **Script loading (`<head>`):** Both `layouts/_default/baseof.html` and `layouts/man/baseof.html` preconnect to `pagead2.googlesyndication.com` and `googleads.g.doubleclick.net` and load `adsbygoogle.js`. Ad blocking recovery (`fundingchoicesmessages.google.com` / error-protection snippet) is disabled.
- **Utility page gating:** `layouts/partials/ad-init.html` skips `404`, `search`, and `redirect` layouts.
- **Lazy loading (`layouts/partials/ad-init.html`):**
  - Eager units (`slotTop`, `compact` units, `bb-code-editor-1`, `hub-bottom-1`) push immediately (guarded against `data-adsbygoogle-status="done"` to avoid duplicate `TagError`s).
  - Units with `.ad-lazy` (`slotMid`, `slotBottom` on `medium`/`long`, `bb-code-editor-2`) push via `IntersectionObserver` with `rootMargin: '800px 0px'`, flushing any earlier unpushed lazy units in DOM order so `adsbygoogle.push({})` always matches the observed slot.
- **Unfilled / blocked collapse:**
  - `MutationObserver` watches `data-ad-status` on each `<ins.adsbygoogle>`, adding `.ad-empty` immediately when `data-ad-status` is `"unfilled"` or `"unfill-optimized"` and removing `.ad-empty` if a late-arriving ad later transitions to `data-ad-status="filled"`.
  - A `5000ms` fallback timer adds `.ad-empty` if `adsbygoogle.js` is blocked or fails to insert an iframe (while keeping `MutationObserver` active for late fills).
- **CSS reservations (`static/css/site.css`):**
  - `.ad-slot`: `min-height: 300px`, `margin: 2rem auto`, `text-align: center`, desktop `max-width: 728px`.
  - `.ad-slot.ad-empty`: `min-height: 0; margin: 0`, with `.ad-slot.ad-empty ins.adsbygoogle[data-ad-status="unfilled"], .ad-slot.ad-empty ins.adsbygoogle[data-ad-status="unfill-optimized"] { display: none !important; height: 0 !important; }` so confirmed unfilled slots collapse cleanly while late-loading scripts can still fill slots after the 5s timer.
  - `.ad-slot:not(.ad-empty)::before`: renders a muted `"Advertisement"` micro-label.

---

## 6. Verification Guardrail

Run the live-site verification suite (defaults `--base-url` to `https://www.systutorials.com`):

```bash
python3 scripts/verify-live-site.py
```
