---
title: "mongoc_client_pool_set_oidc_callback(3)"
name: "mongoc_client_pool_set_oidc_callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_oidc_callback/"
description: "mongoc_client_pool_set_oidc_callback – Register a callback for the MONGODB-OIDC authentication mechanism."
---

<pre><code>bool
mongoc_client_pool_set_oidc_callback(mongoc_client_pool_t *pool,
                                     const mongoc_oidc_callback_t *callback);</code></pre><p>Register a callback for the MONGODB-OIDC authentication mechanism.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>callback</b>: A mongoc_oidc_callback_t.</li>
</ul><h2>RETURNS</h2>
<p>Returns true on success. Returns false and logs on error.</p> <h2>THREAD SAFETY</h2>
<p>This function can only be called once on a pool, and must be called before the first call to mongoc_client_pool_pop().</p>
<p><b>See also:</b></p> <pre>mongoc_client_set_oidc_callback() for setting a callback on a single-threaded client.
mongoc_oidc_callback_t
mongoc_oidc_callback_params_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
