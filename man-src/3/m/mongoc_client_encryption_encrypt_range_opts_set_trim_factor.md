---
title: "mongoc_client_encryption_encrypt_range_opts_set_trim_factor(3)"
name: "mongoc_client_encryption_encrypt_range_opts_set_trim_factor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_range_opts_set_trim_factor/"
description: "mongoc_client_encryption_encrypt_range_opts_set_trim_factor – Added in version 1.28.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_range_opts_set_trim_factor (
     mongoc_client_encryption_encrypt_range_opts_t *range_opts, int32_t trim_factor);</code></pre><p>Added in version 1.28.0.</p><p>Sets trim factor for explicit encryption. Only applies when the algorithm set by mongoc_client_encryption_encrypt_opts_set_algorithm() is "Range". It is an error to set trim factor when algorithm is not "Range".</p><p>The trim factor may be used to tune performance. When omitted, a default value is used.</p><p>Trim factor must match the value set in the encryptedFields of the destination collection. It is an error to set a different value.</p><h2>PARAMETERS</h2> <ul> <li><b>range_opts</b>: A mongoc_client_encryption_encrypt_range_opts_t</li> <li><b>trim_factor</b>: A non-negative trim factor.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_range_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
