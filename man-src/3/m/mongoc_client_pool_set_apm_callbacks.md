---
title: "mongoc_client_pool_set_apm_callbacks(3)"
name: "mongoc_client_pool_set_apm_callbacks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_apm_callbacks/"
description: "mongoc_client_pool_set_apm_callbacks – Register a set of callbacks to receive Application Performance Monitoring events."
---

<pre><code>bool
mongoc_client_pool_set_apm_callbacks (mongoc_client_pool_t *pool,
                                      mongoc_apm_callbacks_t *callbacks,
                                      void *context);</code></pre><p>Register a set of callbacks to receive Application Performance Monitoring events.</p><p>The callbacks are copied by the pool and may be safely destroyed by the caller after this API call completes. If a context is passed, it is the application's responsibility to ensure context remains valid for the lifetime of the pool.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>callbacks</b>: A mongoc_apm_callbacks_t.</li> <li><b>context</b>: Optional pointer to include with each event notification.</li>
</ul><h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and logs an error.</p> <h2>THREAD SAFETY</h2>
<p>This function can only be called once on a pool, and must be called before the first call to mongoc_client_pool_pop().</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
