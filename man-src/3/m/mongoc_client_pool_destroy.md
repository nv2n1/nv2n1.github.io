---
title: "mongoc_client_pool_destroy(3)"
name: "mongoc_client_pool_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_destroy/"
description: "mongoc_client_pool_destroy – Release all resources associated with pool, including freeing the structure."
---

<pre><code>void
mongoc_client_pool_destroy (mongoc_client_pool_t *pool);</code></pre><p>Release all resources associated with pool, including freeing the structure.</p><p>All mongoc_client_t objects obtained from mongoc_client_pool_pop() from pool must be pushed back onto the pool with mongoc_client_pool_push() prior to calling mongoc_client_pool_destroy().</p><p>This method is NOT thread safe, and must only be called by one thread. It should be called once the application is shutting down, and after all other threads that use clients have been joined.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>pool</b>: A mongoc_client_pool_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
