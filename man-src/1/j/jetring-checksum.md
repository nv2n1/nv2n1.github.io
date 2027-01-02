---
title: "jetring-checksum(1)"
name: "jetring-checksum"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-checksum/"
description: "jetring-checksum – manage checksums in jetring index file"
---

<p>jetring-checksum – manage checksums in jetring index file</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-checksum [-u] dir</code></pre><h2>DESCRIPTION</h2>
<p>This command manages checksums in a jetring index file. By default, it checks that each checksum listed in the index file matches the checksum of the changeset file in the jetring directory.</p>
<p>If the -u option is specified, it will upgrade the checksums in the index file. Older versions of jetring used sha1 checksums, and while those are still supported, sha256 checksums are now preferred. to get signed.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7)</p>
