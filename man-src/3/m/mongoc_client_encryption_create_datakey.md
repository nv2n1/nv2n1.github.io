---
title: "mongoc_client_encryption_create_datakey(3)"
name: "mongoc_client_encryption_create_datakey"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_create_datakey/"
description: "mongoc_client_encryption_create_datakey – Creates a new key document in the key vault collection and sets keyid to the UUID of the newly created key if keyid is not NULL."
---

<pre><code>bool
mongoc_client_encryption_create_datakey (
   mongoc_client_encryption_t *client_encryption,
   const char *kms_provider,
   const mongoc_client_encryption_datakey_opts_t *opts,
   bson_value_t *keyid,
   bson_error_t *error);</code></pre><p>Creates a new key document in the key vault collection and sets keyid to the UUID of the newly created key if keyid is not NULL. The new key can be used to configure automatic encryption (see mongoc_client_enable_auto_encryption() and mongoc_client_pool_enable_auto_encryption()) or for explicit encryption (see mongoc_client_encryption_encrypt()).</p><p>The created key document is inserted into the key vault collection (identified via mongoc_client_encryption_opts_set_keyvault_namespace()) with majority write concern.</p><p>keyid is always initialized (even on error). Caller must call bson_value_destroy() &lt;https://www.mongoc.org/libbson/current/bson_value_destroy.html&gt; on keyid to free.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t.</li> <li><b>kms_provider</b>: A string identifying the Key Management Service (KMS) provider used to encrypt the datakey (e.g. &quot;aws&quot; or &quot;local&quot;).</li> <li><b>opts</b>: A mongoc_client_encryption_datakey_opts_t</li> <li><b>keyid</b>: Optional. An uninitialized <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; set to the UUID (BSON binary subtype 0x04) of the newly created key. Must be freed by <b>bson_value_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_value_destroy.html&gt;.</li> <li><b>error</b>: Optional. A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_datakey_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
