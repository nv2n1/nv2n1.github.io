---
title: "mongoc_client_encryption_opts_set_key_vault_namespace(3)"
name: "mongoc_client_encryption_opts_set_key_vault_namespace"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_opts_set_key_vault_namespace/"
description: "mongoc_client_encryption_opts_set_key_vault_namespace – Set the database and collection name of the key vault."
---

<pre><code>void
mongoc_client_encryption_opts_set_keyvault_namespace (
   mongoc_client_encryption_opts_t *opts, const char *db, const char *coll);</code></pre><p>Set the database and collection name of the key vault. The key vault is the specially designated collection containing encrypted data keys for In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_client_encryption_opts_t</li> <li><b>db</b>: The database name of the key vault collection.</li> <li><b>coll</b>: The collection name of the key vault collection.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_new()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
