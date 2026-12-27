---
title: "mongoc_client_encryption_get_keys(3)"
name: "mongoc_client_encryption_get_keys"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_get_keys/"
description: "mongoc_client_encryption_get_keys – Get all the key documents in the key vault collection."
---

<pre><code>mongoc_cursor_t *
mongoc_client_encryption_get_keys (mongoc_client_encryption_t *client_encryption,
                                   bson_error_t *error);</code></pre><p>Get all the key documents in the key vault collection.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t.</li> <li><b>error</b>: Optional. <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>Returns the result of the internal find command if successful. Returns <b>NULL</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
