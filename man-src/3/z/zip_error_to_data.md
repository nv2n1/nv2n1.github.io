---
title: "zip_error_to_data(3)"
name: "zip_error_to_data"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_to_data/"
description: "zip_error_to_data – convert zip_error to return value suitable for ZIP_SOURCE_ERROR"
---

<p><code>zip_error_to_data</code> – convert zip_error to return value suitable for ZIP_SOURCE_ERROR</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_error_to_data(const zip_error_t *ze, void *data, zip_uint64_t len);</code></pre><h2>DESCRIPTION</h2>
<p><code>zip_error_to_data</code>() function converts the zip_error <var>ze</var> into data suitable as return value for <code>ZIP_SOURCE_ERROR</code>. The data is written into the buffer <var>data</var> of size <var>len</var>. If the buffer is not large enough to hold 2 ints, an error is returned.</p> <h2>RETURN VALUES</h2>
<p><code>zip_error_to_data</code>() returns 2*(sizeof int) on success, and -1 on error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_source_function(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_to_data</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
