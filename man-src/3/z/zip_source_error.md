---
title: "zip_source_error(3)"
name: "zip_source_error"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_error/"
description: "zip_source_error – get zip error for data source"
---

<p><code>zip_source_error</code> – get zip error for data source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_error_t *
zip_source_error(zip_source_t *source);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_source_error</code>() function returns the zip error for the data source <var>source</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_code_system(3), zip_error_code_zip(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_error</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
