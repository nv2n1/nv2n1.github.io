# Refreshing the Linux man pages

Tools to rebuild `man-src/` from the manual pages shipped by a current
distribution. The site pages were originally converted from a WordPress
dump of man2html output; this pipeline regenerates them from real roff
sources so the content tracks modern glibc, coreutils, systemd, and
other packages.

## How it works

`convert.py` takes a batch file of `<section>:<name>` lines (add the
word `add` to create a page that does not exist yet), finds the roff
source under `/usr/share/man`, runs `mandoc -Thtml`, and reshapes the
result into the site's Markdown format:

- front matter: `title`, `name`, `section`, `letter`, `url`,
  `description` (NAME line with an en dash)
- `.SH` headings become `<h2>`, `.SS` become `<h3>`
- tagged lists become `<dl>/<dt>/<dd>`, `.EX/.EE` and code-like
  synopsis paragraphs become a single `<pre><code>` block
- references like `foo(2)` become links to `/docs/linux/man/2-foo/`
  when the target page exists (checked against `manifest.jsonl`)
- bodies keep normal UTF-8 characters (a real en dash in the NAME
  line); only `&`, `<`, `>` stay HTML-escaped, and a leading
  NAME/DESCRIPTION/SYNOPSIS heading is dropped, matching the site
  convention that `scripts/fix-man-headings.py` enforces
- POSIX `1p/3p/7p` pages are mapped into sections 1/3/7; the plain
  (non-POSIX) page wins when both exist
- the "Packaged by Ubuntu (...)" version line is stripped; the license
  text is kept

## One-time container setup (Docker)

```bash
docker run -d --name ubuntu-man -e LC_ALL=C.UTF-8 \
  -v "$PWD":/work ubuntu:26.10 sleep infinity

# Official Ubuntu images exclude /usr/share/man at unpack time.
# Remove that config BEFORE installing packages, then reinstall:
docker exec ubuntu-man bash -c \
  'rm -f /etc/dpkg/dpkg.cfg.d/excludes /etc/dpkg/dpkg.cfg.d/docker'

docker exec ubuntu-man bash -c 'apt-get update && apt-get install -y \
  manpages manpages-dev manpages-posix manpages-posix-dev man-db mandoc \
  python3 bash coreutils grep iproute2 systemd sudo util-linux mount \
  fdisk passwd findutils diffutils tar gzip bzip2 xz-utils procps psmisc less'
```

Two Ubuntu 26.10 quirks to know about:

- `coreutils` is a metapackage whose default implementation is
  `coreutils-from-uutils`, whose man pages are dangling symlinks. To
  get the GNU pages, download the `gnu-coreutils` package and overlay
  its man pages:

  ```bash
  docker exec ubuntu-man bash -c 'cd /tmp && apt-get download gnu-coreutils \
    && dpkg-deb -x gnu-coreutils_*.deb gnu && \
    cp -a gnu/usr/share/man/. /usr/share/man/'
  ```

- `systemctl(1)` moved to section 1 (upstream systemd); the site
  already has it there.

Any package installed before the `excludes` fix is missing its man
pages; reinstall it with `apt-get install --reinstall <pkg>`.

## Bulk regeneration tool (`refresh_all.py`)

`refresh_all.py` automates the full pipeline in Python (container setup,
source discovery, chunked parallel `mandoc` conversion, HTML/front-matter
validation, quarantine of failing pages, atomic `man-src/` and
`manifest.jsonl` updates, and checkpoint/resume) and prints a compact
summary so AI agents (`opencode`, `agy`, etc.) spend credits only on real
converter edge cases.

### 1. One-time container setup

```bash
python3 scripts/refresh-man-pages/refresh_all.py setup-container
# Optional: install additional Ubuntu packages whose man pages you want:
python3 scripts/refresh-man-pages/refresh_all.py setup-container \
  --extra-packages openssh-client openssh-server curl git openssl
```

### 2. Discover refreshable pages

```bash
python3 scripts/refresh-man-pages/refresh_all.py discover \
  --stale-out /tmp/man-refresh-work/stale.txt
```

`--stale-out` lists manifest pages with no installed source in the container
so you can decide which `--extra-packages` to install.

### 3. Run bulk regeneration (resumable, parallel, validated)

```bash
# Dry run first (writes nothing to man-src/ or manifest.jsonl)
python3 scripts/refresh-man-pages/refresh_all.py run --sections 1 --dry-run

# Refresh in resumable, PR-sized runs (at most 500 changed pages per PR)
python3 scripts/refresh-man-pages/refresh_all.py run \
  --sections 1,2,3,4,5,6,7,8 \
  --chunk-size 500 --max-changed 500 --workers 8 \
  --state-file /tmp/man-refresh.state --resume
```

- Valid pages are written to `man-src/` and `manifest.jsonl` is synced
  atomically **after each chunk** (before updating `--state-file`), so a
  crash or `--max-changed` stop never leaves `manifest.jsonl` out of sync.
- Any page that errors during conversion or fails `validate.py` is
  **quarantined** (not written to `man-src/`) and logged to
  `/tmp/man-refresh-work/failures.jsonl` and
  `/tmp/man-refresh-work/failures.batch`.
- Specs not found in `MAN_ROOT` are written to
  `/tmp/man-refresh-work/missing.batch`, and all modified repo-relative
  paths are written to `/tmp/man-refresh-work/changed_files.txt`.
- After fixing a converter edge case in `convert.py`, re-run only the
  failed pages:

  ```bash
  python3 scripts/refresh-man-pages/refresh_all.py run \
    --batch-file /tmp/man-refresh-work/failures.batch
  ```

- Pass `--local` if running directly inside Linux / the container without
  Docker, `--add-new` to also add installed pages not yet in
  `manifest.jsonl`, or `--json` for machine-readable stdout. Note that
  pages added via `--add-new` are not cross-linked from other pages
  converted in the same run (since `manifest.jsonl` is loaded once per
  invocation); a second pass links them.

### Low-token agent runbook (opencode / agy)

To regenerate pages with minimal AI token usage, give the agent this loop:

1. Run `refresh_all.py run --sections <...> --chunk-size 500 --max-changed 500 --workers 8 --state-file /tmp/man-refresh.state --resume --json`.
2. Read the compact JSON summary. Only open `failures.jsonl` if `validation_failed > 0`.
3. If there are failures, fix the root cause in `convert.py`, add a unit test in `test_convert.py`, and retry with `--batch-file /tmp/man-refresh-work/failures.batch`.
4. Verify with `python3 scripts/fix-man-headings.py man-src/` (0 fixes) and `hugo --quiet -d /tmp/hugo-test-build`, then open a PR (see `changed_files.txt` for the exact changed files).

## Manual single-batch workflow (`convert.py`)

```bash
cat > batch.txt <<'EOF'
1:ls
8:ip
2:close_range add
EOF
docker cp man-src/manifest.jsonl ubuntu-man:/work/
docker exec -w /work ubuntu-man python3 convert.py batch.txt out \
  manifest.jsonl --workers 8
```

Validate rendered files directly with:

```bash
python3 scripts/refresh-man-pages/validate.py out/
python3 scripts/fix-man-headings.py man-src/   # must report 0 fixes
hugo --quiet -d /tmp/hugo-test-build
```
