# AdSense Arrangement and Parameters

Reference for the Google AdSense setup across `www.systutorials.com` (`ca-pub-5988258742963952`).

---

## 1. Ad Units Inventory

| Slot ID | AdSense Name & Label | Format | Loading | Surface |
|---|---|---|---|---|
| `4315544630` | `above-the-fold-1` | `rectangle` | Eager | Intro position on `medium` & `long` blog posts and man pages |
| `5987558224` | `in-the-content-1` | `rectangle` | Lazy | Mid-content (~60% text) on `long` blog posts and man pages |
| `3544342269` | `after-the-content-1` | `rectangle` | Lazy | After content on `compact`, `medium` & `long` blog posts and `medium` & `long` man pages |
| `9514121721` | `man-compact-bottom` | `rectangle` | Lazy | After content on `compact` (`150–299` word) man pages |
| `4712122667` | `bb-code-editor-1` | `rectangle` | Eager | Directly below the editor textarea on `/tools/bbeditor/` |
| `8448452066` | `bb-code-editor-2` | `rectangle` | Lazy | Below *Basic Grammar* on `/tools/bbeditor/` |
| `7135370395` | `hub-bottom-1` | `rectangle` | Lazy | Bottom of `/docs/linux/man/`, Academy/Path/Hub pages, and Category pages (`>= 10` posts) |

All ad units across the site use `data-ad-format="rectangle"`. Hub units (`hub-bottom-1`) and the manual blocks in `content/tools/bbeditor.md` use `data-full-width-responsive="true"`, while in-content units (`ad-in-content`) set `data-full-width-responsive="false"` to stay within the content column width on mobile. Auto Ads in the AdSense console is configured for **link intent only** (no in-page banner Auto Ads).

---

## 2. Page-Length Classification

Length tags are generated at CI build time (`.github/workflows/pages.yml`) into gitignored JSON files under `data/`:

- **Blog posts** (`scripts/gen-post-page-length.py` → `data/post-page-length.json`):
  - `short`: `< 150` body words → **0 ads**
  - `compact`: `150–299` body words → **1 ad** (`3544342269`, after content)
  - `medium`: `300–799` body words → **≤ 2 ads**
  - `long`: `>= 800` body words → **≤ 3 ads**
- **Linux man pages** (`scripts/gen-man-page-length.py` → `data/man-page-length.json`):
  - `short`: `< 150` body words → **0 ads**
  - `compact`: `150–299` body words → **1 ad** (`9514121721`, after content)
  - `medium`: `300–799` body words → **≤ 2 ads**
  - `long`: `>= 800` body words → **≤ 3 ads**

---

## 3. Placement & Clearance Rules (`layouts/partials/ad-content.html`)

### Parameters Passed by Callers
- **Blog posts** (`layouts/posts/single.html`):
  `slotTop="4315544630"`, `slotMid="5987558224"`, `slotBottom="3544342269"`, `format="rectangle"`, `intro="paragraphs"`
- **Man pages** (`layouts/man/single.html`):
  `slotTop="4315544630"`, `slotMid="5987558224"`, `slotBottom="3544342269"`, `slotCompact="9514121721"`, `format="rectangle"`, `intro="synopsis"`

### Cut & Spacing Thresholds
| Rule | Value | Purpose |
|---|---|---|
| `$maxShare` | `50%` of visible text | `slotTop` must sit in the top half of the page |
| Intro (`synopsis`) | After `SYNOPSIS` (min `30` chars), else before `SYNOPSIS`, else after section 1/2 (`150` chars), else between first 2 `<pre>` blocks | Places `slotTop` cleanly on man pages |
| Intro (`paragraphs`, `long` posts) | Before first `<h2>` if `>= 120` visible chars and `<= 50%` of text | Prevents `slotTop` from being pushed past tables/lists into `slotMid` |
| Intro (`paragraphs`, fallback) | After 2nd `</p>` (or 3rd `</p>` if `< 300` visible chars) | Standard blog intro placement |
| `$minGap` (mid-content) | `1200` visible chars on both sides | Ensures `slotMid` (at `<h2>` nearest `60%` of text) has clearance from `slotTop` and `slotBottom` |
| `$minBottomGap` | `800` chars (`medium`) / `400` chars (`long`) | Prevents `slotBottom` from stacking right after `slotTop` (`$skipBottom` check) |

---

## 4. Per-Surface Max Ad Caps

| Surface | Max Ads | Template |
|---|---|---|
| Home (`/`), `/search/`, `/404.html`, `/about/`, `/contact/`, `/privacy-policy/`, `/license/`, `/archive/`, `/authors/`, `/categories/` | **0** | `layouts/index.html`, `layouts/_default/*.html` |
| Small categories (`< 10` posts) | **0** | `layouts/_default/term.html` |
| Short posts & short man pages (`< 150w`) | **0** | `layouts/partials/ad-content.html` |
| Compact posts & compact man pages (`150–299w`) | **1** | `layouts/partials/ad-content.html` |
| `/docs/linux/man/`, Academy/Path/Hub pages, Categories (`>= 10` posts) | **1** | `man-landing.html`, `_default/single.html`, `_default/term.html` |
| `/tools/bbeditor/` | **2** | `content/tools/bbeditor.md` |
| Medium posts & medium man pages (`300–799w`) | **≤ 2** | `layouts/partials/ad-content.html` |
| Long posts & long man pages (`800+w`) | **≤ 3** | `layouts/partials/ad-content.html` |

---

## 5. Loading, CLS, Recovery & Utility Gating

- **Script loading (`<head>`):** Both `layouts/_default/baseof.html` and `layouts/man/baseof.html` preconnect to `pagead2.googlesyndication.com` and `googleads.g.doubleclick.net`, load `adsbygoogle.js`, and include `layouts/partials/ad-recovery.html` (Funding Choices + Google error protection).
- **Utility page gating:** `layouts/partials/ad-recovery.html` and `layouts/partials/ad-init.html` skip `404`, `search`, and `redirect` layouts.
- **Lazy loading (`layouts/partials/ad-init.html`):**
  - Eager units (`slotTop`, `bb-code-editor-1`) push immediately.
  - Units with `.ad-lazy` (`slotMid`, `slotBottom`, `man-compact-bottom`, `bb-code-editor-2`, `hub-bottom-1`) push via `IntersectionObserver` with `rootMargin: '800px 0px'`, flushing any earlier unpushed lazy units in DOM order so `adsbygoogle.push({})` always matches the observed slot.
- **Unfilled / blocked collapse:**
  - `MutationObserver` watches `data-ad-status` on each `<ins.adsbygoogle>`, adding `.ad-empty` immediately when `data-ad-status="unfilled"` and removing `.ad-empty` if a late-arriving ad later transitions to `data-ad-status="filled"`.
  - A `5000ms` fallback timer adds `.ad-empty` if `adsbygoogle.js` is blocked or fails to insert an iframe (while keeping `MutationObserver` active for late fills).
- **CSS reservations (`static/css/site.css`):**
  - `.ad-slot`: `min-height: 300px` (280px rectangle + ~20px label), `margin: 2rem auto`, `text-align: center`, desktop `max-width: 728px`.
  - `.ad-slot.ad-empty`: `min-height: 0; margin: 0`.
  - `.ad-slot:not(.ad-empty)::before`: renders a muted `"Advertisement"` micro-label.

---

## 6. Verification Guardrail

Run the live-site verification suite (defaults `--base-url` to `https://www.systutorials.com`):

```bash
python3 scripts/verify-live-site.py
```
