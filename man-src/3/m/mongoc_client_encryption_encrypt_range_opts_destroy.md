---
title: "mongoc_client_encryption_encrypt_range_opts_destroy(3)"
name: "mongoc_client_encryption_encrypt_range_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_range_opts_destroy/"
description: "mongoc_client_encryption_encrypt_range_opts_destroy – Added in version 1.24.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_range_opts_destroy (mongoc_client_encryption_encrypt_range_opts_t *range_opts);</code></pre><p>Added in version 1.24.0.</p><p>Frees resources of a mongoc_client_encryption_encrypt_range_opts_t created with mongoc_client_encryption_encrypt_range_opts_new(). Does nothing if NULL is passed.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>range_opts</b>: A mongoc_client_encryption_encrypt_range_opts_t.</dd>
</dl><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_range_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
