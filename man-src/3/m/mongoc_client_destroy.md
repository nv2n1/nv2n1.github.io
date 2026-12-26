---
title: "mongoc_client_destroy(3)"
name: "mongoc_client_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_destroy/"
description: "mongoc_client_destroy – Release all resources associated with client and free the structure."
---

<pre><code>void
mongoc_client_destroy (mongoc_client_t *client);</code></pre><p>Release all resources associated with client and free the structure. Does nothing if client is NULL.</p><p>Only call mongoc_client_destroy() on a single-threaded client. Do not call on a mongoc_client_t obtained from a mongoc_client_pool_t, which should instead be pushed back with mongoc_client_pool_push().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A mongoc_client_t.</dd>
</dl><p><b>See also:</b></p> <pre>mongoc_client_pool_push() to push a multi-threaded client back onto a pool.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
