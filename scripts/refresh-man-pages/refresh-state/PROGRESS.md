---
title: "Man page refresh progress"
url: "/man-refresh-progress/"
description: "Tracks bulk man-page regeneration batches driven by scripts/refresh-man-pages/refresh_all.py."
layout: post
---

# Man page refresh progress

Each bulk batch refreshes up to 100 already-installed pages via
`scripts/refresh-man-pages/refresh_all.py` and records its completed
`<section>:<name>` specs in `bulk-NNN.state`. To continue a refresh:

    cat scripts/refresh-man-pages/refresh-state/bulk-*.state > /tmp/man-refresh.state
    python3 scripts/refresh-man-pages/refresh_all.py run \
      --max-changed 100 --state-file /tmp/man-refresh.state --resume --json

| Batch | PR | Pages | First page | Last page | Date | State |
|-------|----|-------|------------|-----------|------|-------|
| 1 | [#187](https://github.com/nv2n1/nv2n1.github.io/pull/187) | 16 | open(2) | close_range(2) | 2026-12-20 | (pre-tool) |
| 2 | [#189](https://github.com/nv2n1/nv2n1.github.io/pull/189) | 10 | ssh(1) | close_range(2) | 2026-12-20 | (pre-tool) |
| 3 | [#190](https://github.com/nv2n1/nv2n1.github.io/pull/190) | 20 | cat(1) | mount(8) | 2026-12-21 | (pre-tool) |
| 4 | [#193](https://github.com/nv2n1/nv2n1.github.io/pull/193) | 50 | alias(1) | cvtsudoers(1) | 2026-12-21 | (pre-tool) |
| 1 | [#194](https://github.com/nv2n1/nv2n1.github.io/pull/194) | 100 | addr2line(1) | lsb_release(1) | 2026-12-21 | [bulk-001.state](bulk-001.state) |
| 37 | [#230](https://github.com/nv2n1/nv2n1.github.io/pull/230) | 100 | circo(1) | graphviz(7) | 2026-12-21 | [bulk-037.state](bulk-037.state) |
