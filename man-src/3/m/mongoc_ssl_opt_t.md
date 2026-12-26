---
title: "mongoc_ssl_opt_t(3)"
name: "mongoc_ssl_opt_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_ssl_opt_t/"
description: "mongoc_ssl_opt_t – This structure is used to set the TLS options for a mongoc_client_t or mongoc_client_pool_t."
---

<pre><code>typedef struct {
   const char *pem_file;
   const char *pem_pwd;
   const char *ca_file;
   const char *ca_dir;
   const char *crl_file;
   bool weak_cert_validation;
   bool allow_invalid_hostname;
   void *internal;
   void *padding[6];
} mongoc_ssl_opt_t;</code></pre><p>Note:</p><p>Though some API names include the term "ssl", the C driver only support TLS protocols, which supersede SSL.</p><h2>DESCRIPTION</h2>
<p>This structure is used to set the TLS options for a mongoc_client_t or mongoc_client_pool_t.</p>
<p>Beginning in version 1.2.0, once a pool or client has any TLS options set, all connections use TLS, even if <b>ssl=true</b> is omitted from the MongoDB URI. Before, TLS options were ignored unless <b>tls=true</b> was included in the URI.</p>
<p>As of 1.4.0, the mongoc_client_pool_set_ssl_opts() and mongoc_client_set_ssl_opts() will not only shallow copy the struct, but will also copy the <b>const char*</b>. It is therefore no longer needed to make sure the values remain valid after setting them.</p>
<p><b>See also:</b></p> <pre>Configuring TLS &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/configuring_tls/&gt;</pre>

<pre>mongoc_client_set_ssl_opts()</pre>

<pre>mongoc_client_pool_set_ssl_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
