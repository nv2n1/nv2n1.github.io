---
title: "ZIP_SOURCE_GET_ARGS(3)"
name: "zip_source_get_args"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_get_args/"
description: "ZIP_SOURCE_GET_ARGS – validate and cast arguments to source callback"
---

<p><code>ZIP_SOURCE_GET_ARGS</code> – validate and cast arguments to source callback</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
type *
ZIP_SOURCE_GET_ARGS(type, void *data, zip_uint64_t len, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ZIP_SOURCE_GET_ARGS</code>() macro casts <var>data</var> to a pointer to <var>type</var>.</p> <h2>RETURN VALUES</h2>
<p>On success, <code>ZIP_SOURCE_GET_ARGS</code>() returns <var>data</var>. In case of error, it returns <code>NULL</code> and sets <var>error</var>.</p> <h2>ERRORS</h2>
<p><code>ZIP_SOURCE_GET_ARGS</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>len</var> is less than the size of <var>type</var></dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_source_function(3)</p> <h2>HISTORY</h2>
<p><code>ZIP_SOURCE_GET_ARGS</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
