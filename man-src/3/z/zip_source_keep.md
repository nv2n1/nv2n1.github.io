---
title: "zip_source_keep(3)"
name: "zip_source_keep"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_keep/"
description: "zip_source_keep – increment reference count of zip data source"
---

<p><code>zip_source_keep</code> – increment reference count of zip data source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_source_keep(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_keep</code>() increments the reference count of <var>source</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_free(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_keep</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
