---
title: "mongoc_client_encryption_encrypt_string_opts_set_prefix(3)"
name: "mongoc_client_encryption_encrypt_string_opts_set_prefix"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_opts_set_prefix/"
description: "mongoc_client_encryption_encrypt_string_opts_set_prefix – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_string_opts_set_prefix(
   mongoc_client_encryption_encrypt_string_opts_t *opts,
   mongoc_client_encryption_encrypt_string_prefix_opts_t *popts);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Sets the prefix options for string search encryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_string_opts_t.</li> <li><b>popts</b>: A mongoc_client_encryption_encrypt_string_prefix_opts_t to set as prefix options.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_opts_new()
mongoc_client_encryption_encrypt_string_prefix_opts_new()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
