---
title: "mongoc_client_encryption_encrypt_range_opts_set_precision(3)"
name: "mongoc_client_encryption_encrypt_range_opts_set_precision"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_range_opts_set_precision/"
description: "mongoc_client_encryption_encrypt_range_opts_set_precision – Added in version 1.24.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_range_opts_set_precision (
     mongoc_client_encryption_encrypt_range_opts_t *range_opts, int32_t precision);</code></pre><p>Added in version 1.24.0.</p><p>Sets precision for explicit encryption. Only applies when the algorithm set by mongoc_client_encryption_encrypt_opts_set_algorithm() is "Range". It is an error to set precision when algorithm is not "Range".</p><p>Precision can only be set with double or decimal128 fields. It is an error to set precision if the type of the encryptedFields in the destination collection is not double or decimal128.</p><p>For double and decimal128 fields, min/max/precision must all be set, or all be unset.</p><p>Precision must match the value set in the encryptedFields of the destination collection. It is an error to set a different value.</p><h2>PARAMETERS</h2> <ul> <li><b>range_opts</b>: A mongoc_client_encryption_encrypt_range_opts_t</li> <li><b>precision</b>: A non-negative precision.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_range_opts_set_min()
mongoc_client_encryption_encrypt_range_opts_set_max()
mongoc_client_encryption_encrypt_range_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
