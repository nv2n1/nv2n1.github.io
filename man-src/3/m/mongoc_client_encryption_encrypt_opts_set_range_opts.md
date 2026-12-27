---
title: "mongoc_client_encryption_encrypt_opts_set_range_opts(3)"
name: "mongoc_client_encryption_encrypt_opts_set_range_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_range_opts/"
description: "mongoc_client_encryption_encrypt_opts_set_range_opts – Added in version 1.24.0."
---

<pre><code>void
mongoc_client_encryption_encrypt_opts_set_range_opts (
      mongoc_client_encryption_encrypt_opts_t *opts,
      const mongoc_client_encryption_encrypt_range_opts_t *range_opts);</code></pre><p>Added in version 1.24.0.</p><p>Sets the range_opts for explicit encryption. Only applies when the algorithm set by mongoc_client_encryption_encrypt_opts_set_algorithm() is "Range". It is an error to set range_opts when algorithm is not "Range".</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>range_opts</b>: A mongoc_client_encryption_encrypt_range_opts_t</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_range_opts_new()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
