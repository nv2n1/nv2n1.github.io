---
title: "mongoc_socket_destroy(3)"
name: "mongoc_socket_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_destroy/"
description: "mongoc_socket_destroy – This function releases all resources associated with a mongoc_socket_t."
---

<pre><code>void
mongoc_socket_destroy (mongoc_socket_t *sock);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>sock</b>: A mongoc_socket_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function releases all resources associated with a mongoc_socket_t. This should be called when you are no longer using the socket. Does nothing if <b>sock</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
