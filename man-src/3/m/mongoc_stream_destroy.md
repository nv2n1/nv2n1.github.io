---
title: "mongoc_stream_destroy(3)"
name: "mongoc_stream_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_destroy/"
description: "mongoc_stream_destroy – This function shall release all resources associated with a mongoc_stream_t, including freeing the structure."
---

<pre><code>void
mongoc_stream_destroy (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p>This function shall release all resources associated with a mongoc_stream_t, including freeing the structure. It is invalid to use <b>stream</b> after calling this function. Does nothing if <b>stream</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
