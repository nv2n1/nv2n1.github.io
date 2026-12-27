---
title: "mongoc_client_encryption_encrypt_opts_set_string_opts(3)"
name: "mongoc_client_encryption_encrypt_opts_set_string_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_string_opts/"
description: "mongoc_client_encryption_encrypt_opts_set_string_opts – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_opts_set_string_opts(
   mongoc_client_encryption_encrypt_opts_t *opts,
   const mongoc_client_encryption_encrypt_string_opts_t *string_opts);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Sets the string search encryption options for explicit encryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t.</li> <li><b>string_opts</b>: A mongoc_client_encryption_encrypt_string_opts_t specifying string search options.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_opts_t
mongoc_client_encryption_encrypt_string_opts_new()
mongoc_client_encryption_encrypt_string_opts_set_prefix()
mongoc_client_encryption_encrypt_string_opts_set_suffix()
mongoc_client_encryption_encrypt_string_opts_set_substring()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
