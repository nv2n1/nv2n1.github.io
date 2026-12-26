---
title: "mongoc_stream_flush(3)"
name: "mongoc_stream_flush"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_flush/"
description: "mongoc_stream_flush – 0 is returned on success, otherwise -1 and errno is set."
---

<pre><code>int
mongoc_stream_flush (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p>This function shall flush any buffered bytes in the underlying stream to the physical transport. It mimics the API and semantics of <b>fflush()</b>, forcing a write of user space buffered data.</p>
<p>Not all stream implementations may implement this feature.</p> <h2>RETURNS</h2>
<p>0 is returned on success, otherwise <b>-1</b> and <b>errno</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
