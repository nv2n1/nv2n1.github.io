---
title: "mongoc_client_pool_push(3)"
name: "mongoc_client_pool_push"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_push/"
description: "mongoc_client_pool_push – This function returns a mongoc_client_t back to the client pool."
---

<pre><code>void
mongoc_client_pool_push (mongoc_client_pool_t *pool, mongoc_client_t *client);</code></pre><p>This function returns a mongoc_client_t back to the client pool.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>client</b>: A mongoc_client_t.</li>
</ul><h2>THREAD SAFETY</h2>
<p>This function is safe to call from multiple threads.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
