---
title: "zip_source_is_seekable(3)"
name: "zip_source_is_seekable"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_is_seekable/"
description: "zip_source_is_seekable – check if a source supports seeking"
---

<p><code>zip_source_is_seekable</code> – check if a source supports seeking</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_is_seekable(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_is_seekable</code>() checks if <var>source</var> supports seeking via zip_source_seek(3).</p> <h2>RETURN VALUES</h2>
<p>If the source supports seeking, 1 is returned. Otherwise, 0 is returned.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_seek(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_is_seekable</code>() was added in libzip 1.10.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
