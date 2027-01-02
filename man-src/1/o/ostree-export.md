---
title: "ostree-export(1)"
name: "ostree-export"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-export/"
description: "ostree-export – Generate a tar archive from an OSTree commit"
---

<p>ostree-export – Generate a tar archive from an OSTree commit</p> <h2>SYNOPSIS</h2>
<pre><code>ostree export [OPTIONS...] {BRANCH}</code></pre><h2>DESCRIPTION</h2>
<p>This command generates a GNU tar formatted archive from an OSTree commit. This is useful for cases like backups, converting OSTree commits into Docker images, and the like.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree export exampleos/x86_64/standard | gzip &gt; exampleos-standard.tar.gz</b></p>
