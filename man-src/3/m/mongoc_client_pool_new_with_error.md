---
title: "mongoc_client_pool_new_with_error(3)"
name: "mongoc_client_pool_new_with_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_new_with_error/"
description: "mongoc_client_pool_new_with_error – This function creates a new mongoc_client_pool_t using the mongoc_uri_t provided."
---

<pre><code>mongoc_client_pool_t *
mongoc_client_pool_new_with_error (const mongoc_uri_t *uri,
                                   bson_error_t *error);</code></pre><p>This function creates a new mongoc_client_pool_t using the mongoc_uri_t provided.</p><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>A newly allocated mongoc_client_pool_t that should be freed with mongoc_client_pool_destroy() when no longer in use. On error, <b>NULL</b> is returned and <b>error</b> will be populated with the error description.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
