---
title: "mongoc_client_pool_max_size(3)"
name: "mongoc_client_pool_max_size"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_max_size/"
description: "mongoc_client_pool_max_size – This function sets the maximum number of pooled connections available from a mongoc_client_pool_t."
---

<pre><code>void
mongoc_client_pool_max_size (mongoc_client_pool_t *pool,
                             uint32_t max_pool_size);</code></pre><p>This function sets the maximum number of pooled connections available from a mongoc_client_pool_t.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>max_pool_size</b>: The maximum number of connections which shall be available from the pool.</li>
</ul><h2>THREAD SAFETY</h2>
<p>This function is safe to call from multiple threads.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
