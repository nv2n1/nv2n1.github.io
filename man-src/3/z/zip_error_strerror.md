---
title: "zip_error_strerror(3)"
name: "zip_error_strerror"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_strerror/"
description: "zip_error_strerror – create human-readable string for zip_error"
---

<p><code>zip_error_strerror</code> – create human-readable string for zip_error</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
const char *
zip_error_strerror(zip_error_t *ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_strerror</code>() function returns an error message string corresponding to <var>ze</var> like <a href="/docs/linux/man/3-strerror/">strerror</a>(3). This string will stay valid until the next call to <code>zip_error_strerror</code>() or until zip_error_fini(3) is called.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/3-strerror/">strerror</a>(3), zip_error_fini(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_strerror</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
