---
title: "mongoc_client_encryption_encrypt(3)"
name: "mongoc_client_encryption_encrypt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_encrypt/"
description: "mongoc_client_encryption_encrypt – Performs explicit encryption."
---

<pre><code>bool
mongoc_client_encryption_encrypt (
   mongoc_client_encryption_t *client_encryption,
   const bson_value_t *value,
   mongoc_client_encryption_encrypt_opts_t *opts,
   bson_value_t *ciphertext,
   bson_error_t *error);</code></pre><p>Performs explicit encryption.</p><p>ciphertext is always initialized (even on failure). Caller must call bson_value_destroy() &lt;https://www.mongoc.org/libbson/current/bson_value_destroy.html&gt; to free.</p><p>To insert or query with an "Indexed" or "Range" encrypted payload, use a mongoc_client_t configured with mongoc_auto_encryption_opts_t. The mongoc_auto_encryption_opts_t may be configured to bypass query analysis with mongoc_auto_encryption_opts_set_bypass_query_analysis(). The mongoc_auto_encryption_opts_t must not be configured to bypass automatic encryption with mongoc_auto_encryption_opts_set_bypass_auto_encryption().</p><p>To insert with a Range payload mongoc_client_encryption_encrypt_range_opts_t must be set in opts.</p><p>To query with a Range payload, use mongoc_client_encryption_encrypt_expression()</p><h2>PARAMETERS</h2> <ul> <li><b>client_encryption</b>: A mongoc_client_encryption_t</li> <li><b>value</b>: The value to encrypt.</li> <li><b>opts</b>: A mongoc_client_encryption_encrypt_opts_t.</li> <li><b>ciphertext</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; for the resulting ciphertext (a BSON binary with subtype 6).</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; set on failure.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_encrypt_opts_t</pre>

<pre>mongoc_client_enable_auto_encryption()</pre>

<pre>mongoc_client_decryption_decrypt()</pre>

<pre>mongoc_client_encryption_encrypt_expression()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
