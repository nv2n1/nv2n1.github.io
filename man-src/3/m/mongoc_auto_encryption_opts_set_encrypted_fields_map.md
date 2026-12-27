---
title: "mongoc_auto_encryption_opts_set_encrypted_fields_map(3)"
name: "mongoc_auto_encryption_opts_set_encrypted_fields_map"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_encrypted_fields_map/"
description: "mongoc_auto_encryption_opts_set_encrypted_fields_map – Added in version 1.22.0."
---

<pre><code>void
mongoc_auto_encryption_opts_set_encrypted_fields_map (
   mongoc_auto_encryption_opts_t *opts, const bson_t *encrypted_fields_map);</code></pre><p>Added in version 1.22.0.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>encrypted_fields_map</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; where keys are collection namespaces and values are encrypted fields documents.</li>
</ul><p>Supplying an <b>encrypted_fields_map</b> provides more security than relying on an <b>encryptedFields</b> obtained from the server. It protects against a malicious server advertising a false <b>encryptedFields</b>.</p>
<p>The schema map does not apply to collections encrypted with: Queryable Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/&gt;. See mongoc_auto_encryption_opts_set_schema_map() instead.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
