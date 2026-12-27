---
title: "mongoc_client_encryption_encrypt_string_substring_opts_t(3)"
name: "mongoc_client_encryption_encrypt_string_substring_opts_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_substring_opts_t/"
description: "mongoc_client_encryption_encrypt_string_substring_opts_t – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>typedef struct _mongoc_client_encryption_encrypt_string_substring_opts_t mongoc_client_encryption_encrypt_string_substring_opts_t;</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>StringSubstringOpts specifies options for a Queryable Encryption field supporting "substringPreview" queries. Used to set options for mongoc_client_encryption_encrypt_string_opts_set_substring().</p><p>The "substringPreview" query type is in preview and should be used for experimental workloads only. This feature is unstable and its security is not guaranteed until released as Generally Available (GA). The GA version of this feature may not be backwards compatible with the preview version.</p><p>See also:</p><pre><code>mongoc_client_encryption_encrypt()
mongoc_client_encryption_encrypt_opts_t</code></pre><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
