---
title: "mongoc_client_pool_set_error_api(3)"
name: "mongoc_client_pool_set_error_api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_error_api/"
description: "mongoc_client_pool_set_error_api – Configure how the C Driver reports errors."
---

<pre><code>bool
mongoc_client_pool_set_error_api (mongoc_client_pool_t *client,
                                  int32_t version);</code></pre><p>Configure how the C Driver reports errors. See Setting the Error API Version.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>version</b>: The version of the error API, either <b>MONGOC_ERROR_API_VERSION_LEGACY</b> or <b>MONGOC_ERROR_API_VERSION_2</b>.</li>
</ul><h2>RETURNS</h2>
<p>Returns true if the error API version was set, or logs an error message and returns false if <b>version</b> is invalid.</p> <h2>THREAD SAFETY</h2>
<p>This function can only be called once on a pool, and must be called before the first call to mongoc_client_pool_pop().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
