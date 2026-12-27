---
title: "mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(3)"
name: "mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length/"
description: "mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_string_substring_opts_set_str_max_query_length(
   mongoc_client_encryption_encrypt_string_substring_opts_t *opts,
   int32_t str_max_query_length);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Sets the maximum query length for substring string search encryption options.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_string_substring_opts_t.</li> <li><b>str_max_query_length</b>: The maximum query length for substring search. Must be greater than zero.</li>
</ul><p>The &quot;substringPreview&quot; query type is in preview and should be used for experimental workloads only. This feature is unstable and its security is not guaranteed until released as Generally Available (GA). The GA version of this feature may not be backwards compatible with the preview version.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_substring_opts_new()
mongoc_client_encryption_encrypt_string_opts_set_substring()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
