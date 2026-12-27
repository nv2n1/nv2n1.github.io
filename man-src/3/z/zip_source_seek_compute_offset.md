---
title: "zip_source_seek_compute_offset(3)"
name: "zip_source_seek_compute_offset"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_seek_compute_offset/"
description: "zip_source_seek_compute_offset – validate arguments and compute offset"
---

<p><code>zip_source_seek_compute_offset</code> – validate arguments and compute offset</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_source_seek_compute_offset(zip_uint64_t offset, zip_uint64_t length, void *data, zip_uint64_t data_length, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>Use this function to compute the offset for a <code>ZIP_SOURCE_SEEK</code> or <code>ZIP_SOURCE_SEEK_WRITE</code> command. <var>data</var> and <var>data_length</var> are the arguments to the source callback, <var>offset</var> is the current offset and <var>length</var> is the length of the source data or, for <code>ZIP_SOURCE_SEEK_WRITE</code>, the amount of data written.</p> <h2>RETURN VALUES</h2>
<p>On success, it returns the new offset, on error it returns -1 and sets <var>error</var>.</p> <h2>ERRORS</h2>
<p><code>zip_source_seek_compute_offset</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>One of the arguments is invalid or the seek would place the offset outside the data.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zip_source_function(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_seek_compute_offset</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
