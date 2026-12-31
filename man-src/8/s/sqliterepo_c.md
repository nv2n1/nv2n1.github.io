---
title: "sqliterepo_c(8)"
name: "sqliterepo_c"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sqliterepo_c/"
description: "sqliterepo_c – Generate sqlite db files for a repository in rpm-md format"
---

<p>sqliterepo_c – Generate sqlite db files for a repository in rpm-md format</p> <h2>SYNOPSIS</h2>
<pre><code>sqliterepo_c [options] &lt;repo_directory&gt;</code></pre><h2>OPTIONS</h2> <h3>-V --version</h3>
<p>Show program's version number and exit.</p> <h3>-q --quiet</h3>
<p>Run quietly.</p> <h3>-v --verbose</h3>
<p>Run verbosely.</p> <h3>-f --force</h3>
<p>Overwrite existing DBs.</p> <h3>--keep-old</h3>
<p>Do not remove old DBs. Use only with combination with --force.</p> <h3>--xz</h3>
<p>Use xz for repodata compression.</p> <h3>--compress-type &lt;compress_type&gt;</h3>
<p>Which compression type to use.</p> <h3>--checksum &lt;checksum_type&gt;</h3>
<p>Which checksum type to use in repomd.xml for sqlite DBs.</p> <h3>--local-sqlite</h3>
<p>Gen sqlite DBs locally (into a directory for temporary files). Sometimes, sqlite has a trouble to gen DBs on a NFS mount, use this option in such cases. This option could lead to a higher memory consumption if TMPDIR is set to /tmp or not set at all, because then the /tmp is used and /tmp dir is often a ramdisk.</p>
