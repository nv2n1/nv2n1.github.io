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

## Running a batch

```bash
cat > batch.txt <<'EOF'
1:ls
8:ip
2:close_range add
EOF
docker cp man-src/manifest.jsonl ubuntu-man:/work/
docker exec -w /work ubuntu-man python3 convert.py batch.txt out \
  manifest.jsonl
```

Copy files from `out/<section>/<letter>/<name>.md` into `man-src/`,
keep each existing page's front matter fields (only the description
should change), append new pages to `manifest.jsonl` (next free `id`),
and verify with:

```bash
python3 scripts/fix-man-headings.py man-src/   # must report 0 fixes
hugo --quiet -d /tmp/hugo-test-build
```
