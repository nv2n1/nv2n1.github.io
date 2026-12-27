---
title: "zip_error_code_zip(3)"
name: "zip_error_code_zip"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_code_zip/"
description: "zip_error_code_zip – get libzip error part of zip_error"
---

<p><code>zip_error_code_zip</code> – get libzip error part of zip_error</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_error_code_zip(const zip_error_t *ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_code_zip</code>() function returns the libzip specific part of the error from the zip_error error <var>ze</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_code_system(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_code_zip</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
