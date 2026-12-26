---
title: "mongoc_client_pool_pop(3)"
name: "mongoc_client_pool_pop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_pop/"
description: "mongoc_client_pool_pop – Retrieve a mongoc_client_t from the client pool, or create one."
---

<pre><code>mongoc_client_t *
mongoc_client_pool_pop (mongoc_client_pool_t *pool);</code></pre><p>Retrieve a mongoc_client_t from the client pool, or create one. The total number of clients that can be created from this pool is limited by the URI option "maxPoolSize", default 100. If this number of clients has been created and all are in use, mongoc_client_pool_pop blocks until another thread returns a client with mongoc_client_pool_push(). If the "waitQueueTimeoutMS" URI option was specified with a positive value, then mongoc_client_pool_pop will return NULL when the timeout expires.</p><p>The returned mongoc_client_t must be returned to the pool with mongoc_client_pool_push().</p><p>Note:</p><p>Return a checked out mongoc_client_t to the pool with mongoc_client_pool_push() quickly to encourage reuse of clients among threads.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>pool</b>: A mongoc_client_pool_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_client_t.</p> <h2>THREAD SAFETY</h2>
<p>This function is safe to call from multiple threads.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
