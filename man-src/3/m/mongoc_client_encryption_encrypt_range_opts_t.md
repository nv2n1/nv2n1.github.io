---
title: "mongoc_client_encryption_encrypt_range_opts_t(3)"
name: "mongoc_client_encryption_encrypt_range_opts_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_range_opts_t/"
description: "mongoc_client_encryption_encrypt_range_opts_t – Added in version 1.24.0."
---

<pre><code>typedef struct _mongoc_client_encryption_encrypt_range_opts_t mongoc_client_encryption_encrypt_range_opts_t;</code></pre><p>Added in version 1.24.0.</p><p>RangeOpts specifies index options for a Queryable Encryption field supporting "range" queries. Used to set options for mongoc_client_encryption_encrypt().</p><p>The options min, max, trim factor, sparsity, and range must match the values set in the encryptedFields of the destination collection.</p><p>For double and decimal128 fields, min/max/precision must all be set, or all be unset.</p><p>See also:</p><pre><code>mongoc_client_encryption_encrypt()
mongoc_client_encryption_encrypt_opts_t</code></pre><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
