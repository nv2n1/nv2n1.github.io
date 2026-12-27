---
title: "mongoc_client_get_crypt_shared_version(3)"
name: "mongoc_client_get_crypt_shared_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_crypt_shared_version/"
description: "mongoc_client_get_crypt_shared_version – Obtain the version string of the crypt_shared <https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/> that is loaded for auto-encryption on..."
---

<pre><code>const char *
mongoc_client_get_crypt_shared_version (const mongoc_client_t *client);</code></pre><p>Obtain the version string of the crypt_shared &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/&gt; that is loaded for auto-encryption on the given client. If no crypt_shared &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/&gt; library is loaded, the returned pointer will be NULL.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A live mongoc_client_t</dd>
</dl><h2>RETURNS</h2>
<p>A pointer to a null-terminated character array string designating the version of crypt_shared &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/&gt; that was loaded for auto-encryption with <b>client</b>. If no crypt_shared &lt;https://www.mongodb.com/docs/manual/core/queryable-encryption/reference/shared-library/&gt; library is loaded, or auto-encryption is not loaded for the given <b>client</b>, the returned pointer will be <b>NULL</b>. The pointed-to array must not be modified or freed. The returned pointer is only valid for the lifetime of <b>client</b>.</p>
<p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>mongoc_client_encryption_get_crypt_shared_version()</dd>
</dl>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
