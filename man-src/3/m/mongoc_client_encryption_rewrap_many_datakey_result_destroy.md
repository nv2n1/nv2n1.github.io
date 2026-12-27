---
title: "mongoc_client_encryption_rewrap_many_datakey_result_destroy(3)"
name: "mongoc_client_encryption_rewrap_many_datakey_result_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_rewrap_many_datakey_result_destroy/"
description: "mongoc_client_encryption_rewrap_many_datakey_result_destroy – Frees resources of a mongoc_client_encryption_rewrap_many_datakey_result_t created with mongoc_client_encryption_rewrap_many_datakey_result_new()."
---

<pre><code>void
mongoc_client_encryption_rewrap_many_datakey_result_destroy (
   mongoc_client_encryption_rewrap_many_datakey_result_t *result);</code></pre><p>Frees resources of a mongoc_client_encryption_rewrap_many_datakey_result_t created with mongoc_client_encryption_rewrap_many_datakey_result_new(). Does nothing if NULL is passed.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>result</b>: A mongoc_client_encryption_rewrap_many_datakey_result_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
