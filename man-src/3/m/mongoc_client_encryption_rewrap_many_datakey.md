---
title: "mongoc_client_encryption_rewrap_many_datakey(3)"
name: "mongoc_client_encryption_rewrap_many_datakey"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_rewrap_many_datakey/"
description: "mongoc_client_encryption_rewrap_many_datakey – Rewraps zero or more data keys in the key vault collection that match the provided filter."
---

<pre><code>bool
mongoc_client_encryption_rewrap_many_datakey (
   mongoc_client_encryption_t *client_encryption,
   const bson_t *filter,
   const char *provider,
   const bson_t *master_key,
   mongoc_client_encryption_rewrap_many_datakey_result_t *result,
   bson_error_t *error);</code></pre><p>Rewraps zero or more data keys in the key vault collection that match the provided filter.</p><p>A NULL argument for filter is equivalent to being given an empty document (match all).</p><p>If provider is NULL, rewraps matching data keys with their current KMS provider and master key.</p><p>If provider is not NULL, rewraps matching data keys with the new KMS provider as described by master_key. The master_key document must conform to the Client Side Encryption specification &lt;https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.md#masterkey&gt;.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t.</li> <li><b>filter</b>: The filter to use when finding data keys to rewrap in the key vault collection.</li> <li><b>provider</b>: The new KMS provider to use to encrypt the data keys, or <b>NULL</b> to use the current KMS provider(s).</li> <li><b>master_key</b>: The master key fields corresponding to the new KMS provider when <b>provider</b> is not <b>NULL</b>.</li> <li><b>result</b>: An optional mongoc_client_encryption_rewrap_many_datakey_result_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; set on failure.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_rewrap_many_datakey_result_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
