---
title: "zip_error_init_with_code(3)"
name: "zip_error_init_with_code"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_init_with_code/"
description: "zip_error_init, zip_error_init_with_code – initialize zip_error structure"
---

<p><code>zip_error_init</code>, <code>zip_error_init_with_code</code> – initialize zip_error structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_init(zip_error_t *error);
void
zip_error_init_with_code(zip_error_t *error, int ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_init</code>() function initializes the zip_error pointed to by <var>error</var>. <var>*error</var> must be allocated before calling <code>zip_error_init</code>().</p>
<p>The <code>zip_error_init_with_code</code>() function does the same, but additionally sets the zip error code to <var>ze</var> and sets the system error code to the current <a href="/docs/linux/man/3-errno/">errno</a>(3) value, if appropriate.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_fini(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_init</code>() and <code>zip_error_init_with_code</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
