---
title: "mongoc_client_encryption_encrypt_string_substring_opts_destroy(3)"
name: "mongoc_client_encryption_encrypt_string_substring_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_substring_opts_destroy/"
description: "mongoc_client_encryption_encrypt_string_substring_opts_destroy – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_string_substring_opts_destroy(mongoc_client_encryption_encrypt_string_substring_opts_t *opts);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Frees a mongoc_client_encryption_encrypt_string_substring_opts_t created with mongoc_client_encryption_encrypt_string_substring_opts_new().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_client_encryption_encrypt_string_substring_opts_t to destroy.</dd>
</dl><p>The &quot;substringPreview&quot; query type is in preview and should be used for experimental workloads only. This feature is unstable and its security is not guaranteed until released as Generally Available (GA). The GA version of this feature may not be backwards compatible with the preview version.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_substring_opts_new()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
