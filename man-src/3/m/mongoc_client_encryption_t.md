---
title: "mongoc_client_encryption_t(3)"
name: "mongoc_client_encryption_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_t/"
description: "mongoc_client_encryption_t provides utility functions for In-Use Encryption <https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption>."
---

<pre><code>typedef struct _mongoc_client_encryption_t mongoc_client_encryption_t;</code></pre><p>mongoc_client_encryption_t provides utility functions for In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;.</p><h2>THREAD SAFETY</h2>
<p>mongoc_client_encryption_t is NOT thread-safe and should only be used in the same thread as the mongoc_client_t that is configured via mongoc_client_encryption_opts_set_keyvault_client().</p> <h2>LIFECYCLE</h2>
<p>The key vault client, configured via mongoc_client_encryption_opts_set_keyvault_client(), must outlive the mongoc_client_encryption_t.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>mongoc_client_pool_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt; for libmongoc</pre>

<pre>The MongoDB Manual for Client-Side Field Level Encryption &lt;https://www.mongodb.com/docs/manual/core/security-client-side-encryption/&gt;</pre>

<pre>The MongoDB Manual for Queryable Encryption &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
