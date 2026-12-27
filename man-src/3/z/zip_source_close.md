---
title: "zip_source_close(3)"
name: "zip_source_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_close/"
description: "zip_source_close – close zip_source (which was open for reading)"
---

<p><code>zip_source_close</code> – close zip_source (which was open for reading)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_close(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_close</code>() closes <var>source</var>, indicating that no more data will be read.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_free(3), zip_source_open(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_close</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
