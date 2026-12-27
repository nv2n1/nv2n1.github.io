---
title: "mongoc_client_encryption_encrypt_opts_set_keyid(3)"
name: "mongoc_client_encryption_encrypt_opts_set_keyid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt_opts_set_keyid/"
description: "mongoc_client_encryption_encrypt_opts_set_keyid – Identifies the data key to use for encryption."
---

<pre><code>void
mongoc_client_encryption_encrypt_opts_set_keyid (
   mongoc_client_encryption_encrypt_opts_t *opts, const bson_value_t *keyid);</code></pre><p>Identifies the data key to use for encryption. This option is mutually exclusive with mongoc_client_encryption_encrypt_opts_set_keyaltname().</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t</li> <li><b>keyid</b>: The UUID (BSON binary subtype 0x04) corresponding to the <b>_id</b> of the data key.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_opts_set_keyaltname()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
