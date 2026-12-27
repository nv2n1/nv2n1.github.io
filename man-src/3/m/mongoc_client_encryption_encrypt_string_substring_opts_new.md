---
title: "mongoc_client_encryption_encrypt_string_substring_opts_new(3)"
name: "mongoc_client_encryption_encrypt_string_substring_opts_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_substring_opts_new/"
description: "mongoc_client_encryption_encrypt_string_substring_opts_new – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>mongoc_client_encryption_encrypt_string_substring_opts_t *
mongoc_client_encryption_encrypt_string_substring_opts_new(void);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><h2>RETURNS</h2>
<p>A new mongoc_client_encryption_encrypt_string_substring_opts_t that must be freed with mongoc_client_encryption_encrypt_string_substring_opts_destroy().</p>
<p>The &quot;substringPreview&quot; query type is in preview and should be used for experimental workloads only. This feature is unstable and its security is not guaranteed until released as Generally Available (GA). The GA version of this feature may not be backwards compatible with the preview version.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_substring_opts_destroy()
mongoc_client_encryption_encrypt_string_opts_set_substring()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
