---
title: "zip_source_open(3)"
name: "zip_source_open"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_open/"
description: "zip_source_open – open zip_source for reading"
---

<p><code>zip_source_open</code> – open zip_source for reading</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_open(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_open</code>() opens <var>source</var> for reading.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_begin_write(3), zip_source_close(3), zip_source_read(3), zip_source_seek(3), zip_source_tell(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_open</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
