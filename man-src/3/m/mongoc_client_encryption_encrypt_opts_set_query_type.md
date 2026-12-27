---
title: "mongoc_client_encryption_encrypt_opts_set_query_type(3)"
name: "mongoc_client_encryption_encrypt_opts_set_query_type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_query_type/"
description: "mongoc_client_encryption_encrypt_opts_set_query_type – Added in version 1.22.0."
---

<pre><code>#define MONGOC_ENCRYPT_QUERY_TYPE_EQUALITY "equality"
#define MONGOC_ENCRYPT_QUERY_TYPE_RANGE "range"
#define MONGOC_ENCRYPT_QUERY_TYPE_RANGEPREVIEW "rangePreview" // Deprecated.
#define MONGOC_ENCRYPT_QUERY_TYPE_SUBSTRINGPREVIEW "substringPreview" // Deprecated.
#define MONGOC_ENCRYPT_QUERY_TYPE_SUBSTRINGPREVIEW "substring"
#define MONGOC_ENCRYPT_QUERY_TYPE_PREFIXPREVIEW "prefixPreview" // Deprecated.
#define MONGOC_ENCRYPT_QUERY_TYPE_PREFIX "prefix"
#define MONGOC_ENCRYPT_QUERY_TYPE_SUFFIXPREVIEW "suffixPreview" // Deprecated.
#define MONGOC_ENCRYPT_QUERY_TYPE_SUFFIX "suffix"
void mongoc_client_encryption_encrypt_opts_set_query_type (
   mongoc_client_encryption_encrypt_opts_t *opts, const char* query_type);</code></pre><p>Added in version 1.22.0.</p><p>Sets the query type for explicit encryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>query_type</b>: A query type to use for explicit encryption.</li>
</ul><p><b>See also:</b></p> <pre>See CSFLE explicit encryption &lt;explicit-encryption-csfle&gt; and Queryable Encryption &lt;explicit-encryption-qe&gt; for query type usage.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
