---
title: "mongoc_client_encryption_opts_set_kms_providers(3)"
name: "mongoc_client_encryption_opts_set_kms_providers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_opts_set_kms_providers/"
description: "mongoc_client_encryption_opts_set_kms_providers"
---

<pre><code>void
mongoc_client_encryption_opts_set_kms_providers (
   mongoc_client_encryption_opts_t *opts, const bson_t *kms_providers);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_client_encryption_opts_t</li> <li><b>kms_providers</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing configuration for an external Key Management Service (KMS).</li>
</ul><p><b>kms_providers</b> is a BSON document containing configuration for each KMS provider.</p>
<p>KMS providers are specified as a string of the form <b>&lt;KMS provider type&gt;</b> or <b>&lt;KMS provider type&gt;:&lt;KMS provider name&gt;</b>. The supported KMS provider types are <b>aws</b>, <b>azure</b>, <b>gcp</b>, <b>local</b>, and <b>kmip</b>. The optional name enables configuring multiple KMS providers with the same KMS provider type (e.g. <b>aws:name1</b> and <b>aws:name2</b> can refer to different AWS accounts). At least one KMS provider must be specified.</p>
<p>Supported forms of the KMS provider type <b>aws</b> include:</p> 
<pre>aws: {
   accessKeyId: String,
   secretAccessKey: String
}
// To pass temporary credentials:
aws: {
   accessKeyId: String,
   secretAccessKey: String
   sessionToken: String
}
// To request credentials from the environment:
aws: {}
</pre>
<p>Supported forms of the KMS provider type <b>local</b> include:</p> 
<pre>local: {
   // key is used to encrypt/decrypt data keys:
   key: &quot;&lt;96 byte BSON binary of subtype 0&gt;&quot; or String // May be passed as a base64 encoded string.
}
</pre>
<p>Supported forms of the KMS provider type <b>azure</b> include:</p> 
<pre>azure: {
   tenantId: String,
   clientId: String,
   clientSecret: String,
   identityPlatformEndpoint: Optional&lt;String&gt; // Defaults to login.microsoftonline.com
}
// To pass an accessToken directly:
azure: {
   accessToken: String
}
// To request credentials from the environment:
azure: {}
</pre>
<p>Supported forms of the KMS provider type <b>gcp</b> include:</p> 
<pre>gcp: {
   email: String,
   privateKey: byte[] or String, // May be passed as a base64 encoded string.
   endpoint: Optional&lt;String&gt; // Defaults to oauth2.googleapis.com
}
// To pass an accessToken directly:
gcp: {
   accessToken: String
}
// To request credentials from the environment:
gcp: {}
</pre>
<p>Supported forms of the KMS provider type <b>kmip</b> include:</p> 
<pre>kmip: {
   endpoint: String
}
</pre>
<p>KMS providers may include an optional name suffix separate with a colon. This enables configuring multiple KMS providers with the same KMS provider type. Example:</p> 
<pre>&quot;aws:name1&quot;: {
   accessKeyId: String,
   secretAccessKey: String
},
&quot;aws:name2&quot;: {
   accessKeyId: String,
   secretAccessKey: String
}
</pre>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_new()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
