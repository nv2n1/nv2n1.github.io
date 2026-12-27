---
title: "mongoc_client_encryption_encrypt_range_opts_set_min(3)"
name: "mongoc_client_encryption_encrypt_range_opts_set_min"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_range_opts_set_min/"
description: "mongoc_client_encryption_encrypt_range_opts_set_min – Added in version 1.24.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_range_opts_set_min (
     mongoc_client_encryption_encrypt_range_opts_t *range_opts,
     const bson_value_t *min);</code></pre><p>Added in version 1.24.0.</p><p>Sets the minimum value of the range for explicit encryption. Only applies when the algorithm set by mongoc_client_encryption_encrypt_opts_set_algorithm() is "Range". It is an error to set minimum when algorithm is not "Range".</p><p>The minimum must match the value set in the encryptedFields of the destination collection. It is an error to set a different value.</p><p>For double and decimal128 fields, min/max/precision must all be set, or all be unset.</p><h2>PARAMETERS</h2> <ul> <li><b>range_opts</b>: A mongoc_client_encryption_encrypt_range_opts_t</li> <li><b>min</b>: The minimum bson value of the range.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_range_opts_set_precision()
mongoc_client_encryption_encrypt_range_opts_set_max()
mongoc_client_encryption_encrypt_range_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
