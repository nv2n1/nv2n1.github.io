# EthicalAds Arrangement and AdSense Fallback

Reference for the ad setup across `www.systutorials.com`.

- **Primary network:** EthicalAds (`data-ea-publisher="systutorialscom"`)
- **Format & theme:** Single horizontal image placement (`class="horizontal adaptive flat"`, `data-ea-type="image"`) placed above the fold and outside the main reading flow
- **Contextual targeting:** Relies on EthicalAds' crawler (`EthicalAds Analyzer`); no manual `data-ea-keywords` attributes
- **Fallback network:** Single dynamic Google AdSense unit (`ca-pub-5988258742963952`) loaded only when EthicalAds returns no ad, fails to load, or times out

---

## 1. Per-Surface Placements

Every monetized page renders **exactly one** `*-top` placement via `layouts/partials/ad.html` (or inline on `/tools/bbeditor/`):

| Placement ID | AdSense Fallback Slot | Surface | Rule | Template |
|---|---|---|---|---|
| `post-top` | `4315544630` | Blog posts | Skip if `< 150` body words (`short`) | `layouts/posts/single.html` |
| `man-top` | `4315544630` | Linux man pages | Skip if `< 150` body words (`short`) | `layouts/man/single.html` |
| `home-top` | `7135370395` | Home (`/`) | Always shown (after hero intro, before first `<h2>`) | `layouts/index.html` |
| `search-top` | `7135370395` | Search (`/search/`) | Always shown (above Google Programmable Search) | `layouts/_default/search.html` |
| `archive-top` | `7135370395` | Archive (`/archive/`) | Always shown (below intro line) | `layouts/_default/archive.html` |
| `archive-year-top` | `7135370395` | Archive year (`/archive/YYYY/`) | Skip if `< 10` posts | `layouts/_default/archive-year.html` |
| `authors-top` | `7135370395` | Authors index (`/authors/`) | Always shown (below `<h1>`) | `layouts/_default/authors.html` |
| `categories-top` | `7135370395` | Categories index (`/categories/`) | Always shown (below intro line) | `layouts/_default/categories.html` |
| `category-top` | `7135370395` | Category term (`/category/<slug>/`) | Skip if `< 10` posts | `layouts/_default/term.html` |
| `author-top` | `7135370395` | Author term (`/author/<slug>/`) | Skip if `< 10` posts | `layouts/_default/term.html` |
| `hub-top` | `7135370395` | Academy, Path, and Hub pages | Always shown (above first `<h2>`) | `layouts/_default/single.html` |
| `man-landing-top` | `7135370395` | Linux man landing (`/docs/linux/man/`) | Always shown (above section table) | `layouts/man/man-landing.html` |
| `bbeditor-top` | `4712122667` | BBCode editor (`/tools/bbeditor/`) | Always shown (above `<textarea id="editor">`) | `content/tools/bbeditor.md` |

Ad-free pages: `/404.html`, redirect stubs, `/about/`, `/contact/`, `/privacy-policy/`, `/license/`, short posts/man pages (`< 150` words), and category/author/archive-year pages with `< 10` posts.

---

## 2. Page-Length Classification

Length tags are generated at CI build time (`.github/workflows/pages.yml`) into gitignored JSON files under `data/`:

- **Blog posts** (`scripts/gen-post-page-length.py` -> `data/post-page-length.json`):
  - `short`: `< 150` body words -> **0 ads**
  - `compact` (`150-299w`), `medium` (`300-799w`), `long` (`>= 800w`) -> **1 ad** (`post-top`)
- **Linux man pages** (`scripts/gen-man-page-length.py` -> `data/man-page-length.json`):
  - `short`: `< 150` body words -> **0 ads**
  - `compact` (`150-299w`), `medium` (`300-799w`), `long` (`>= 800w`) -> **1 ad** (`man-top`)

If a page-length JSON file is absent during a local build, both templates fall back to checking `.WordCount < 150`.

---

## 3. Loading, Single-Network Policy, and Fallback (`layouts/partials/ad-init.html`)

EthicalAds' publisher policy requires **one ad per page** and prohibits showing EthicalAds alongside competing ad networks on the same page:

- **Head scripts:** `layouts/_default/baseof.html` and `layouts/man/baseof.html` preconnect to `media.ethicalads.io` and `server.ethicalads.io` and load `ethicalads.min.js` asynchronously (gated to skip `404` and `redirect` layouts). No static `adsbygoogle.js` or `<ins class="adsbygoogle">` is emitted in HTML.
- **Fallback trigger:** `ad-init.html` waits for `ethicalads.wait`. It triggers the AdSense fallback only when:
  - `ethicalads.wait` resolves with an empty array (`!placements.length`),
  - `ethicalads.wait` rejects,
  - `ethicalads.min.js` fires `error` (`window.__eaError`), or
  - a `4000ms` safety timer expires before `window.ethicalads.wait` is available.
- **Clean swap:** Before injecting `adsbygoogle.js` and creating `<ins class="adsbygoogle">`, `ad-init.html` clears `slot.innerHTML = ''` so the EthicalAds DOM is completely removed before AdSense loads. It also adds `.ad-slot-adsense` so the `"Advertisement"` micro-label and `100px` min-height only apply to the AdSense fallback.
- **Unfilled/blocked collapse:** A `MutationObserver` watches `data-ad-status` (`unfilled` or `unfill-optimized`) plus a `5000ms` timer to add `.ad-empty` and collapse unused space if the fallback AdSense unit is blocked or unfilled.
- **Why JS does not check `campaign_type !== "paid"`:** During EthicalAds' initial site review, EthicalAds serves non-paid/house ads to verify placement. Keep house campaigns enabled until approved, then disable **Allow house campaigns** in the dashboard so unfilled paid impressions return an empty response and trigger the AdSense fallback.

---

## 4. Styling (`static/css/site.css`)

- EthicalAds custom properties (`--ea-bgcolor`, `--ea-bgcolor-dark`, `--ea-color-link*`, `--ea-color-link-bold*`, `--ea-color-link-callout*`, `--ea-font-family`, `--ea-image-placement-width-horizontal`) match the site's light and dark color scheme (`prefers-color-scheme: dark` via the `.adaptive` class).
- **CLS reservation:** `.ad-slot` reserves `min-height: 172px` on mobile (`< 480px`) and `min-height: 156px` at `>= 480px` desktop with vertical flex centering (`display: flex; flex-direction: column; justify-content: center;`) so content below does not jump downward when EthicalAds loads. Redundant outer `1em` top margin on `.ea-content` and bottom margin on `.ea-callout` are trimmed to `0`.
- EthicalAds renders its own `"Ad by EthicalAds"` attribution, so the `"Advertisement"` micro-label is scoped strictly to `.ad-slot.ad-slot-adsense:not(.ad-empty)`.
- `.ad-slot` stays excluded from Pagefind/search indexing patterns and centers the horizontal card with `max-width: 728px` on desktop.

---

## 5. Dashboard Configuration

1. **EthicalAds dashboard -> Settings -> Record placements:** Enable this so impressions, clicks, and CTR are tracked per placement `id` (`post-top`, `man-top`, `home-top`, etc.).
2. **EthicalAds dashboard -> Settings -> Control advertiser campaign types:** Keep house campaigns enabled during the initial placement review. After paid ads are approved, disable **Allow house campaigns** so unfilled paid views trigger the AdSense fallback.
3. **Google AdSense console:** Turn off Auto Ads (link intent) so AdSense only runs inside the single fallback slot when EthicalAds returns no ad.
4. **`static/ads.txt`:** Keep committed for the AdSense fallback.

---

## 6. Verification Guardrail

Run the verification suite against a local build or live deployment (defaults `--base-url` to `https://www.systutorials.com`):

```bash
python3 scripts/verify-live-site.py
```
