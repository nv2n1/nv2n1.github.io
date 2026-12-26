---
title: "mongoc_stream_close(3)"
name: "mongoc_stream_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_close/"
description: "mongoc_stream_close – 0 on success, otherwise -1 and errno is set."
---

<pre><code>int
mongoc_stream_close (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p>This function shall close underlying file-descriptors of <b>stream</b>.</p> <h2>RETURNS</h2>
<p><b>0</b> on success, otherwise <b>-1</b> and <b>errno</b> is set.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_destroy()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
