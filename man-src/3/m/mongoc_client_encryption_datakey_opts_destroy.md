---
title: "mongoc_client_encryption_datakey_opts_destroy(3)"
name: "mongoc_client_encryption_datakey_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_datakey_opts_destroy/"
description: "mongoc_client_encryption_datakey_opts_destroy – Frees resources of a mongoc_client_encryption_datakey_opts_t created with mongoc_client_encryption_datakey_opts_new()."
---

<pre><code>void
mongoc_client_encryption_datakey_opts_destroy (mongoc_client_encryption_datakey_opts_t *opts);</code></pre><p>Frees resources of a mongoc_client_encryption_datakey_opts_t created with mongoc_client_encryption_datakey_opts_new(). Does nothing if NULL is passed.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_client_encryption_datakey_opts_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
