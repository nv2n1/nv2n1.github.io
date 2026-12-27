---
title: "mongoc_auto_encryption_opts_set_key_vault_client_pool(3)"
name: "mongoc_auto_encryption_opts_set_key_vault_client_pool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_key_vault_client_pool/"
description: "mongoc_auto_encryption_opts_set_key_vault_client_pool – Set an optional separate mongoc_client_pool_t to use during key lookup for automatic encryption and decryption."
---

<pre><code>void
mongoc_auto_encryption_opts_set_keyvault_client_pool (
   mongoc_auto_encryption_opts_t *opts, mongoc_client_pool_t *pool);</code></pre><p>Set an optional separate mongoc_client_pool_t to use during key lookup for automatic encryption and decryption. Only applies to automatic encryption on a mongoc_client_pool_t. It is invalid to set this for automatic encryption on a single-threaded mongoc_client_t.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_auto_encryption_opts_t.</li> <li><b>pool</b>: A mongoc_client_pool_t to use for key queries. This client pool should <i>not</i> have automatic encryption enabled, as it will only execute <b>find</b> commands against the key vault collection to retrieve keys for automatic encryption and decryption. This <b>pool</b> MUST outlive any mongoc_client_pool_t which has been enabled to use it through mongoc_client_pool_enable_auto_encryption().</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_pool_enable_auto_encryption()</pre>

<pre>mongoc_auto_encryption_opts_set_keyvault_client()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
