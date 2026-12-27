---
title: "mongoc_client_encryption_get_key(3)"
name: "mongoc_client_encryption_get_key"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_get_key/"
description: "mongoc_client_encryption_get_key – Get a key document in the key vault collection that has the given keyid."
---

<pre><code>bool
mongoc_client_encryption_get_key (mongoc_client_encryption_t *client_encryption,
                                  const bson_value_t *keyid,
                                  bson_t *key_doc,
                                  bson_error_t *error);</code></pre><p>Get a key document in the key vault collection that has the given keyid.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t.</li> <li><b>keyid</b>: The UUID (BSON binary subtype 0x04) of the key to get.</li> <li><b>key_doc</b>: Optional. An uninitialized <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; set to the resulting key document, or an empty document value if the key does not exist. Must be freed by <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</li> <li><b>error</b>: Optional. <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
