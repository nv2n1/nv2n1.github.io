---
title: "mongoc_client_pool_set_appname(3)"
name: "mongoc_client_pool_set_appname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_appname/"
description: "mongoc_client_pool_set_appname – This function is identical to mongoc_client_set_appname() except for client pools."
---

<pre><code>bool
mongoc_client_pool_set_appname (mongoc_client_pool_t *pool, const char *appname)</code></pre><p>This function is identical to mongoc_client_set_appname() except for client pools.</p><p>Also note that mongoc_client_set_appname() cannot be called on a client retrieved from a client pool.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>appname</b>: The application name, of length at most <b>MONGOC_HANDSHAKE_APPNAME_MAX</b>.</li>
</ul><h2>RETURNS</h2>
<p>Returns true if appname was set. If appname is too long, returns false and logs an error.</p> <h2>THREAD SAFETY</h2>
<p>This function can only be called once on a pool, and must be called before the first call to mongoc_client_pool_pop().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
