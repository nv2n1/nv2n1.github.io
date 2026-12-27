---
title: "mongoc_client_encryption_datakey_opts_set_keymaterial(3)"
name: "mongoc_client_encryption_datakey_opts_set_keymaterial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_datakey_opts_set_keymaterial/"
description: "mongoc_client_encryption_datakey_opts_set_keymaterial – Key material is used to encrypt and decrypt data."
---

<pre><code>void
mongoc_client_encryption_datakey_opts_set_keymaterial (
   mongoc_client_encryption_datakey_opts_t *opts,
   const uint8_t *data,
   uint32_t len);</code></pre><p>Sets the custom key material to be used by the data key for encryption and decryption.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_datakey_opts_t</li> <li><b>data</b>: A pointer to the bytes constituting the custom key material.</li> <li><b>len</b>: The length of the bytes constituting the custom key material.</li>
</ul><h2>DESCRIPTION</h2>
<p>Key material is used to encrypt and decrypt data. If custom key material is not provided, the key material for the new data key is generated from a cryptographically secure random device.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
