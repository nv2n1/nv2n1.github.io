---
title: "mongoc_client_pool_set_ssl_opts(3)"
name: "mongoc_client_pool_set_ssl_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_set_ssl_opts/"
description: "mongoc_client_pool_set_ssl_opts – Though some API names include the term \"ssl\", the C driver only support TLS protocols, which supersede SSL."
---

<pre><code>#ifdef MONGOC_ENABLE_SSL
void
mongoc_client_pool_set_ssl_opts (mongoc_client_pool_t *pool,
                                 const mongoc_ssl_opt_t *opts);
#endif</code></pre><p>Note:</p><p>Though some API names include the term "ssl", the C driver only support TLS protocols, which supersede SSL.</p><p>This function is identical to mongoc_client_set_ssl_opts() except for client pools. It ensures that all clients retrieved from mongoc_client_pool_pop() or mongoc_client_pool_try_pop() are configured with the same TLS settings.</p><p>The mongoc_ssl_opt_t struct is copied by the pool along with the strings it points to (pem_file, pem_pwd, ca_file, ca_dir, and crl_file) so they don't have to remain valid after the call to mongoc_client_pool_set_ssl_opts().</p><p>A call to mongoc_client_pool_set_ssl_opts() overrides all TLS options set through the connection string with which the mongoc_client_pool_t was constructed.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>opts</b>: A mongoc_ssl_opt_t.</li>
</ul><h2>THREAD SAFETY</h2>
<p>This function can only be called once on a pool, and must be called before the first call to mongoc_client_pool_pop().</p> <h2>AVAILABILITY</h2>
<p>This feature requires that the MongoDB C driver was compiled with <b>-DENABLE_SSL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
