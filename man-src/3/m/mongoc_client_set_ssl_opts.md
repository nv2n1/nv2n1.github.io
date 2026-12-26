---
title: "mongoc_client_set_ssl_opts(3)"
name: "mongoc_client_set_ssl_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_ssl_opts/"
description: "mongoc_client_set_ssl_opts – Though some API names include the term \"ssl\", the C driver only support TLS protocols, which supersede SSL."
---

<pre><code>#ifdef MONGOC_ENABLE_SSL
void
mongoc_client_set_ssl_opts (mongoc_client_t *client,
                            const mongoc_ssl_opt_t *opts);
#endif</code></pre><p>Note:</p><p>Though some API names include the term "ssl", the C driver only support TLS protocols, which supersede SSL.</p><p>Sets the TLS (SSL) options to use when connecting to TLS enabled MongoDB servers.</p><p>The mongoc_ssl_opt_t struct is copied by the client along with the strings it points to (pem_file, pem_pwd, ca_file, ca_dir, and crl_file) so they don't have to remain valid after the call to mongoc_client_set_ssl_opts().</p><p>A call to mongoc_client_set_ssl_opts() overrides all TLS options set through the connection string with which the mongoc_client_t was constructed.</p><p>It is a programming error to call this function on a client from a mongoc_client_pool_t. Instead, call mongoc_client_pool_set_ssl_opts() on the pool before popping any clients.</p><p>Changed in version 2.0.0: This function logs an error and immediately returns if client is from a mongoc_client_pool_t. Previously this function unsafely applied the options to the pooled client.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>opts</b>: A mongoc_ssl_opt_t.</li>
</ul><h2>AVAILABILITY</h2>
<p>This feature requires that the MongoDB C driver was compiled with <b>-DENABLE_SSL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
