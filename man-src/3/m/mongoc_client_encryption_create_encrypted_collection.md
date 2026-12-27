---
title: "mongoc_client_encryption_create_encrypted_collection(3)"
name: "mongoc_client_encryption_create_encrypted_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_create_encrypted_collection/"
description: "mongoc_client_encryption_create_encrypted_collection – Create a new collection with Queryable Encryption <https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/> enabled."
---

<pre><code>mongoc_collection_t*
mongoc_client_encryption_create_encrypted_collection (
      mongoc_client_encryption_t *enc,
      mongoc_database_t *database,
      const char *name,
      const bson_t *in_options,
      bson_t *out_options,
      const char *kms_provider,
      const bson_t *opt_masterKey,
      bson_error_t *error);</code></pre><p>Create a new collection with Queryable Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/&gt; enabled. Requires a valid mongoc_client_encryption_t object to operate.</p><p>Added in version 1.24.0.</p><p>See also:</p><p>This function is a convenience API wrapping mongoc_database_create_collection().</p><h2>PARAMETERS</h2> <ul> <li><b>enc</b>: The mongoc_client_encryption_t to be used to configure encryption for the new collection.</li> <li><b>database</b>: The mongoc_database_t in which the new collection will be created.</li> <li><b>name</b>: The name of the new collection.</li> <li><b>in_options</b>: The options for the new collection. (See below).</li> <li><b>out_options</b>: An optional output option for the final create-collection options. Should point to storage for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;. The pointed-to object must be destroyed by the caller. If <b>NULL</b>, has no effect.</li> <li><b>kms_provider</b>: The name of the KMS provider to use for generating new data encryption keys for encrypted fields within the collection.</li> <li><b>opt_masterKey</b>: If provided, used as the masterkey option when data encryption keys need to be created. (See: mongoc_client_encryption_datakey_opts_set_masterkey())</li> <li><b>error</b>: Optional output parameter pointing to storage for a <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;. If an error occurs, will be initialized with error information.</li>
</ul><h2>RETURNS</h2>
<p>If successful, this function returns a new mongoc_collection_t object. Upon failure, returns <b>NULL</b> and initializes <b>*error</b> with an error indicating the reason for failure. The returned collection object must be freed by the caller.</p> <h2>CREATION OPTIONS</h2>
<p>The <b>in_options</b> parameter behaves similarly to the <b>opts</b> parameter for mongoc_database_create_collection(), which accepts the options for the <b>create</b> MongoDB command (Documented here &lt;https://www.mongodb.com/docs/manual/reference/command/create&gt;). The <b>in_options</b> document accepted here is different in one important way:</p>
<p>The <b>$.encryptedFields.fields</b> array is <i>required</i> by this function, and, unlike the schema documented for the <b>create</b> command, accepts a value of <b>null</b> for the <b>keyId</b> parameter on each array element.</p>
<p>This function has the following as-if effect:</p> <dl> 
<dt>1.</dt> 
<dd>A new set of options O will be created based on <b>in_options</b>.</dd> 
<dt>2.</dt> 
<dd>For each element F in the <b>$.encryptedFields.fields</b> array of O:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>If F contains a <b>&quot;keyId&quot;: null</b> element, a new data encryption key K_f will be created as-if by calling the mongoc_client_encryption_create_datakey(), using the relevant arguments that were given to <b>mongoc_client_encryption_create_encrypted_collection</b>.</dd> 
<dt>2.</dt> 
<dd>The ID of K_f will be used to replace the <b>&quot;keyId&quot;: null</b> element within F.</dd>
</dl>
<dl> 
<dt>3.</dt> 
<dd>A collection will be created using the options O.</dd> 
<dt>4.</dt> 
<dd>If <b>out_options</b> is not <b>NULL</b>, O will be written to <b>out_options</b>.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
