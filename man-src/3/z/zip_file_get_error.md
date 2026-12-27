---
title: "zip_file_get_error(3)"
name: "zip_file_get_error"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_get_error/"
description: "zip_file_get_error – extract zip_error from zip_file"
---

<p><code>zip_file_get_error</code> – extract zip_error from zip_file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_error_t *
zip_file_get_error(zip_file_t *zf);</code></pre><h2>DESCRIPTION</h2>
<p><code>zip_file_get_error</code>() function returns the zip_error associated with the zip_file <var>zf</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_get_error</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
