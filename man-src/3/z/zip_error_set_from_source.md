---
title: "zip_error_set_from_source(3)"
name: "zip_error_set_from_source"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_set_from_source/"
description: "zip_error_set_from_source – fill in zip_error structure from source"
---

<p><code>zip_error_set_from_source</code> – fill in zip_error structure from source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
void
zip_error_set_from_source(zip_error_t *ze, zip_source_t *src);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_set_from_source</code>() function sets the zip_error pointed to by <var>ze</var> to the error reported by <var>src</var> as returned by zip_error_source(3). <var>ze</var> must be allocated and initialized with zip_error_init(3) before calling <code>zip_error_set_from_source</code>().</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_init(3), zip_error_set(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_set_from_source</code>() was added in libzip 1.10.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
