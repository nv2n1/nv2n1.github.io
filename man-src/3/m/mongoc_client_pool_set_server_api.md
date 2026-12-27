---
title: "mongoc_client_pool_set_server_api(3)"
name: "mongoc_client_pool_set_server_api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_server_api/"
description: "mongoc_client_pool_set_server_api – Set the API version to use for clients created through pool."
---

<pre><code>bool
mongoc_client_pool_set_server_api (mongoc_client_pool_t *pool,
                                   const mongoc_server_api_t *api,
                                   bson_error_t *error);</code></pre><p>Set the API version to use for clients created through pool. Once the API version is set on a pool, it may not be changed to a new value. Attempting to do so will cause this method to fail and set error.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>api</b>: A mongoc_server_api_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>True if the version was successfully set, false if not. On failure, <b>error</b> will be set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
