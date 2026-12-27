---
title: "mongoc_client_encryption_opts_set_keyvault_client(3)"
name: "mongoc_client_encryption_opts_set_keyvault_client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_opts_set_keyvault_client/"
description: "mongoc_client_encryption_opts_set_keyvault_client – Set the mongoc_client_t to use during key creation and key lookup for encryption and decryption."
---

<pre><code>void
mongoc_client_encryption_opts_set_keyvault_client (
   mongoc_client_encryption_opts_t *opts,
   mongoc_client_t *keyvault_client);</code></pre><p>Set the mongoc_client_t to use during key creation and key lookup for encryption and decryption. This may be either a single-threaded or multi-threaded client (i.e. a client obtained from a mongoc_client_pool_t).</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_opts_t.</li> <li><b>client</b>: A mongoc_client_t to use for key lookup and creation. This <b>client</b> MUST outlive any mongoc_client_encryption_t configured to use it with mongoc_client_encryption_new().</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_new()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
