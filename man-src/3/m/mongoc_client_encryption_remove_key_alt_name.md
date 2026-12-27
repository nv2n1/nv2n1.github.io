---
title: "mongoc_client_encryption_remove_key_alt_name(3)"
name: "mongoc_client_encryption_remove_key_alt_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_remove_key_alt_name/"
description: "mongoc_client_encryption_remove_key_alt_name – Remove keyaltname from the set of keyAltNames in the key document with UUID keyid."
---

<pre><code>bool
mongoc_client_encryption_remove_key_alt_name (
   mongoc_client_encryption_t *client_encryption,
   const bson_value_t *keyid,
   const char *keyaltname,
   bson_t *key_doc,
   bson_error_t *error);</code></pre><p>Remove keyaltname from the set of keyAltNames in the key document with UUID keyid.</p><p>Also removes the keyAltNames field from the key document if it would otherwise be empty.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t.</li> <li><b>keyid</b>: The UUID (BSON binary subtype 0x04) of the key to remove the key alternate name from.</li> <li><b>keyaltname</b>: The key alternate name to remove.</li> <li><b>key_doc</b>: Optional. An uninitialized <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; set to the value of the key document before removal of the key alternate name, or an empty document the key does not exist. Must be freed by <b>bson_value_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_value_destroy.html&gt;.</li> <li><b>error</b>: Optional. <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
