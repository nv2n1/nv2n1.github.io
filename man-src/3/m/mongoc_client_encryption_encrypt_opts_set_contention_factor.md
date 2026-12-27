---
title: "mongoc_client_encryption_encrypt_opts_set_contention_factor(3)"
name: "mongoc_client_encryption_encrypt_opts_set_contention_factor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_contention_factor/"
description: "mongoc_client_encryption_encrypt_opts_set_contention_factor – Added in version 1.22.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_opts_set_contention_factor (
    mongoc_client_encryption_encrypt_opts_t *opts, int64_t contention_factor);</code></pre><p>Added in version 1.22.0.</p><p>Sets a contention factor for explicit encryption. Only applies when the algorithm set by mongoc_client_encryption_encrypt_opts_set_algorithm() is "Indexed" or "Range". It is an error to set the contention factor when algorithm is not "Indexed" or "Range". If contention factor is not supplied, it defaults to a value of 0.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>contention_factor</b>: A non-negative contention factor.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
