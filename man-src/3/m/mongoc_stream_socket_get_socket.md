---
title: "mongoc_stream_socket_get_socket(3)"
name: "mongoc_stream_socket_get_socket"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_socket_get_socket/"
description: "mongoc_stream_socket_get_socket – A mongoc_stream_socket_t."
---

<pre><code>mongoc_socket_t *
mongoc_stream_socket_get_socket (mongoc_stream_socket_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_socket_t.</dd>
</dl><p>Retrieves the underlying mongoc_socket_t for a mongoc_stream_socket_t.</p> <h2>RETURNS</h2>
<p>A mongoc_stream_socket_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
