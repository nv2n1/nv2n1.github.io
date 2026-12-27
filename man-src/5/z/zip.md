---
title: "zip(5)"
name: "zip"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zip/"
description: "zip – zip archive structure"
---

<p><code>zip</code> – zip archive structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_t *archive;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>zip</code> represents an open zip archive and is used for all functions accessing and modifying archives.</p>
<p>It is created with zip_open(3), zip_open_from_source(3), or zip_fdopen(3).</p>
<p>It is closed with zip_close(3) (keeping changes) or zip_discard(3) (discarding changes).</p>
<p>All objects representing parts of an archive (like <var>zip_file_t</var>) are only valid while the archive remains open.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3), zip_discard(3), zip_fopen(3), zip_open(3), zip_open_from_source(3)</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
