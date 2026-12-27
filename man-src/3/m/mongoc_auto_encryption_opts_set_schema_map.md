---
title: "mongoc_auto_encryption_opts_set_schema_map(3)"
name: "mongoc_auto_encryption_opts_set_schema_map"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_schema_map/"
description: "mongoc_auto_encryption_opts_set_schema_map"
---

<pre><code>void
mongoc_auto_encryption_opts_set_schema_map (mongoc_auto_encryption_opts_t *opts,
                                            const bson_t *schema_map);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>schema_map</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; where keys are collection namespaces and values are JSON schemas.</li>
</ul><p>Supplying a schema map provides more security than relying on JSON Schemas obtained from the server. It protects against a malicious server advertising a false JSON Schema, which could trick the client into sending unencrypted data that should be encrypted.</p>
<p>Schemas supplied in the schema map only apply to configuring automatic encryption for Client-Side Field Level Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#client-side-field-level-encryption&gt;. Other validation rules in the JSON schema will not be enforced by the driver and will result in an error.</p>
<p>The following is an example of a schema map which configures automatic encryption for the collection <b>db.coll</b>:</p> 
<pre>{
     &quot;db.coll&quot;: {
         &quot;properties&quot;: {
         &quot;encrypted_string&quot;: {
             &quot;encrypt&quot;: {
             &quot;keyId&quot;: [
                 {
                 &quot;$binary&quot;: {
                     &quot;base64&quot;: &quot;AAAAAAAAAAAAAAAAAAAAAA==&quot;,
                     &quot;subType&quot;: &quot;04&quot;
                 }
                 }
             ],
             &quot;bsonType&quot;: &quot;string&quot;,
             &quot;algorithm&quot;: &quot;AEAD_AES_256_CBC_HMAC_SHA_512-Deterministic&quot;
             }
         }
         },
         &quot;bsonType&quot;: &quot;object&quot;
     }
 }
</pre>
<p>The schema map does not apply to collections encrypted with: Queryable Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/&gt;. Use mongoc_auto_encryption_opts_set_encrypted_fields_map() instead.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
