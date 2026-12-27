---
title: "zip_error_set(3)"
name: "zip_error_set"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_set/"
description: "zip_error_set – fill in zip_error structure"
---

<p><code>zip_error_set</code> – fill in zip_error structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_set(zip_error_t *ze, int le, int se);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_set</code>() function sets the zip_error pointed to by <var>ze</var> to the libzip error code <var>le</var> and the system error code <var>se</var>.</p>
<p><var>ze</var> must be allocated and initialized with zip_error_init(3) before calling <code>zip_error_set</code>().</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_init(3), zip_error_set_from_source(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_set</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
