---
title: "mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(3)"
name: "mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive/"
description: "mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive – Changed in version 2.4.0: Renamed from the now-deprecated text API."
---

<pre><code>void
mongoc_client_encryption_encrypt_string_opts_set_diacritic_sensitive(
   mongoc_client_encryption_encrypt_string_opts_t *opts,
   bool diacritic_sensitive);</code></pre><p>Changed in version 2.4.0: Renamed from the now-deprecated text API.</p><p>Sets whether string search is diacritic sensitive.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_string_opts_t.</li> <li><b>diacritic_sensitive</b>: If true, string search is diacritic sensitive.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_string_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
