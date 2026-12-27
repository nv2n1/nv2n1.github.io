---
title: "zip_source_free(3)"
name: "zip_source_free"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_free/"
description: "zip_source_free – free zip data source"
---

<p><code>zip_source_free</code> – free zip data source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_source_free(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_free</code>() decrements the reference count of <var>source</var> and frees it if the reference count drops to 0. If <var>source</var> is <code>NULL</code>, it does nothing.</p>
<p><i>NOTE</i>: This function should not be called on a <var>source</var> after it was used successfully in a zip_open_from_source(3), zip_file_add(3), or zip_file_replace(3) call.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_keep(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_free</code>() was added in libzip 0.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
