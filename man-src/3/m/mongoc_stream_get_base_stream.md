---
title: "mongoc_stream_get_base_stream(3)"
name: "mongoc_stream_get_base_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_get_base_stream/"
description: "mongoc_stream_get_base_stream – A mongoc_stream_t or NULL."
---

<pre><code>mongoc_stream_t *
mongoc_stream_get_base_stream (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p>This function shall fetch the underlying stream for streams that wrap a base stream. Such implementations include mongoc_stream_buffered_t and mongoc_stream_tls_t.</p> <h2>RETURNS</h2>
<p>A mongoc_stream_t or <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
