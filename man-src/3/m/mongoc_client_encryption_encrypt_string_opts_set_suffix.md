---
title: "mongoc_client_encryption_encrypt_string_opts_set_suffix(3)"
name: "mongoc_client_encryption_encrypt_string_opts_set_suffix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_opts_set_suffix/"
description: "mongoc_client_encryption_encrypt_string_opts_set_suffix – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_string_opts_set_suffix(
   mongoc_client_encryption_encrypt_string_opts_t *opts,
   mongoc_client_encryption_encrypt_string_suffix_opts_t *sopts);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Sets the suffix options for string search encryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_string_opts_t.</li> <li><b>sopts</b>: A mongoc_client_encryption_encrypt_string_suffix_opts_t to set as suffix options.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_opts_new()
mongoc_client_encryption_encrypt_string_suffix_opts_new()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
