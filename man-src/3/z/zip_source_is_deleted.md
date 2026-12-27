---
title: "zip_source_is_deleted(3)"
name: "zip_source_is_deleted"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_is_deleted/"
description: "zip_source_is_deleted – check if zip_source is deleted"
---

<p><code>zip_source_is_deleted</code> – check if zip_source is deleted</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_is_deleted(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_is_deleted</code>() returns whether the zip_source was deleted. This can for example happen when all entries are removed from a zip archive.</p> <h2>RETURN VALUES</h2>
<p><code>zip_source_is_deleted</code>() returns 1 if the zip_source is deleted and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_is_deleted</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
