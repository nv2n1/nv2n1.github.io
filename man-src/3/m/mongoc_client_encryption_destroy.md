---
title: "mongoc_client_encryption_destroy(3)"
name: "mongoc_client_encryption_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_destroy/"
description: "mongoc_client_encryption_destroy – Release all resources associated with client_encryption and free the structure."
---

<pre><code>void
mongoc_client_encryption_destroy (
   mongoc_client_encryption_t *client_encryption);</code></pre><p>Release all resources associated with client_encryption and free the structure. Does nothing if client_encryption is NULL.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client_encryption</b>: A mongoc_client_encryption_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
