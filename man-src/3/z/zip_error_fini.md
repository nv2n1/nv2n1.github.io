---
title: "zip_error_fini(3)"
name: "zip_error_fini"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_fini/"
description: "zip_error_fini – clean up zip_error structure"
---

<p><code>zip_error_fini</code> – clean up zip_error structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_fini(zip_error_t *ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_fini</code>() function cleans up and frees internally allocated memory of the zip_error pointed to by <var>ze</var>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_init(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_fini</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
