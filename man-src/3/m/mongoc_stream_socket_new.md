---
title: "mongoc_stream_socket_new(3)"
name: "mongoc_stream_socket_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_socket_new/"
description: "mongoc_stream_socket_new – A newly allocated mongoc_stream_socket_t that should be freed with mongoc_stream_destroy() when no longer in use."
---

<pre><code>mongoc_stream_t *
mongoc_stream_socket_new (mongoc_socket_t *socket);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>socket</b>: A mongoc_socket_t.</dd>
</dl><p>Creates a new mongoc_stream_socket_t using the mongoc_socket_t provided.</p>
<p><b>Warning:</b></p> <p>This function transfers ownership of <b>socket</b> to the newly allocated stream.</p><h2>RETURNS</h2>
<p>A newly allocated mongoc_stream_socket_t that should be freed with mongoc_stream_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
