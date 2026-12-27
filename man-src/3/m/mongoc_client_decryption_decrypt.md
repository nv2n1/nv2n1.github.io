---
title: "mongoc_client_decryption_decrypt(3)"
name: "mongoc_client_decryption_decrypt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_decryption_decrypt/"
description: "mongoc_client_decryption_decrypt – Performs explicit decryption."
---

<pre><code>bool
mongoc_client_encryption_decrypt (mongoc_client_encryption_t *client_encryption,
                                  const bson_value_t *ciphertext,
                                  bson_value_t *value,
                                  bson_error_t *error);</code></pre><p>Performs explicit decryption.</p><p>value is always initialized (even on failure). Caller must call bson_value_destroy() &lt;https://www.mongoc.org/libbson/current/bson_value_destroy.html&gt; to free.</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t</li> <li><b>ciphertext</b>: The ciphertext (a BSON binary with subtype 6) to decrypt.</li> <li><b>value</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; for the resulting decrypted value.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; set on failure.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>mongoc_client_encryption_encrypt()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
