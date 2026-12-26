---
title: "mongoc_client_pool_try_pop(3)"
name: "mongoc_client_pool_try_pop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_try_pop/"
description: "mongoc_client_pool_try_pop – This function is identical to mongoc_client_pool_pop() except it will return NULL instead of blocking for a client to become available."
---

<pre><code>mongoc_client_t *
mongoc_client_pool_try_pop (mongoc_client_pool_t *pool);</code></pre><p>This function is identical to mongoc_client_pool_pop() except it will return NULL instead of blocking for a client to become available.</p><p>Note:</p><p>Return a checked out mongoc_client_t to the pool with mongoc_client_pool_push() quickly to encourage reuse of clients among threads.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>pool</b>: A mongoc_client_pool_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_client_t if one is immediately available, otherwise <b>NULL</b>.</p> <h2>THREAD SAFETY</h2>
<p>This function is safe to call from multiple threads.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
