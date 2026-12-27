---
title: "mongoc_client_encryption_encrypt_opts_set_keyaltname(3)"
name: "mongoc_client_encryption_encrypt_opts_set_keyaltname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_keyaltname/"
description: "mongoc_client_encryption_encrypt_opts_set_keyaltname – Identifies the data key to use for encryption."
---

<pre><code>void
mongoc_client_encryption_encrypt_opts_set_keyaltname (
   mongoc_client_encryption_encrypt_opts_t *opts, const char *keyaltname);</code></pre><p>Identifies the data key to use for encryption. This option is mutually exclusive with mongoc_client_encryption_encrypt_opts_set_keyid().</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>keyaltname</b>: A string identifying a data key by alternate name.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_opts_set_keyid()</pre>

<pre>mongoc_client_encryption_datakey_opts_set_keyaltnames()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
