---
title: "mongoc_client_encryption_encrypt_opts_set_algorithm(3)"
name: "mongoc_client_encryption_encrypt_opts_set_algorithm"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_algorithm/"
description: "mongoc_client_encryption_encrypt_opts_set_algorithm – Sets the algorithm for explicit encryption."
---

<pre><code>#define MONGOC_AEAD_AES_256_CBC_HMAC_SHA_512_RANDOM "AEAD_AES_256_CBC_HMAC_SHA_512-Random"
#define MONGOC_AEAD_AES_256_CBC_HMAC_SHA_512_DETERMINISTIC "AEAD_AES_256_CBC_HMAC_SHA_512-Deterministic"
#define MONGOC_ENCRYPT_ALGORITHM_INDEXED "Indexed"
#define MONGOC_ENCRYPT_ALGORITHM_UNINDEXED "Unindexed"
#define MONGOC_ENCRYPT_ALGORITHM_RANGE "Range"
#define MONGOC_ENCRYPT_ALGORITHM_RANGEPREVIEW "RangePreview" // Deprecated.
#define MONGOC_ENCRYPT_ALGORITHM_TEXTPREVIEW "TextPreview" // Deprecated.
#define MONGOC_ENCRYPT_ALGORITHM_STRING "String"
void
mongoc_client_encryption_encrypt_opts_set_algorithm (
   mongoc_client_encryption_encrypt_opts_t *opts, const char *algorithm);</code></pre><p>Sets the algorithm for explicit encryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>algorithm</b>: A <b>char *</b> identifying the algorithm.</li>
</ul><p><b>See also:</b></p> <pre>See CSFLE explicit encryption &lt;explicit-encryption-csfle&gt; and Queryable Encryption &lt;explicit-encryption-qe&gt; for algorithm usage.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
