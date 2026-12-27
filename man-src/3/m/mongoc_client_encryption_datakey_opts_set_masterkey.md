---
title: "mongoc_client_encryption_datakey_opts_set_masterkey(3)"
name: "mongoc_client_encryption_datakey_opts_set_masterkey"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_datakey_opts_set_masterkey/"
description: "mongoc_client_encryption_datakey_opts_set_masterkey – Setting the masterkey is required when creating a data key with the KMS provider types: aws, azure, gcp, and kmip."
---

<pre><code>void
mongoc_client_encryption_datakey_opts_set_masterkey (
   mongoc_client_encryption_datakey_opts_t *opts, const bson_t *masterkey);</code></pre><p>Identifies the masterkey for the Key Management Service (KMS) provider used to encrypt a new data key.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_datakey_opts_t</li> <li><b>masterkey</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; document describing the KMS provider specific masterkey.</li>
</ul><h2>DESCRIPTION</h2>
<p>Setting the masterkey is required when creating a data key with the KMS provider types: <b>aws</b>, <b>azure</b>, <b>gcp</b>, and <b>kmip</b>.</p>
<p>Setting the masterkey is prohibited with the KMS provider type <b>local</b>.</p>
<p>The format of <b>masterkey</b> for the KMS provider type <b>aws</b> is as follows:</p> 
<pre>{
   region: String,
   key: String, /* The Amazon Resource Name (ARN) to the AWS customer master key (CMK). */
   endpoint: Optional&lt;String&gt; /* An alternate host identifier to send KMS requests to. May include port number. Defaults to &quot;kms.&lt;region&gt;.amazonaws.com&quot; */
}
</pre>
<p>The format of <b>masterkey</b> for the KMS provider type <b>azure</b> is as follows:</p> 
<pre>{
   keyVaultEndpoint: String, /* Host with optional port. Example: &quot;example.vault.azure.net&quot;. */
   keyName: String,
   keyVersion: Optional&lt;String&gt; /* A specific version of the named key, defaults to using the key's primary version. */
}
</pre>
<p>The format of <b>masterkey</b> for the KMS provider type <b>gcp</b> is as follows:</p> 
<pre>{
   projectId: String,
   location: String,
   keyRing: String,
   keyName: String,
   keyVersion: Optional&lt;String&gt;, /* A specific version of the named key, defaults to using the key's primary version. */
   endpoint: Optional&lt;String&gt; /* Host with optional port. Defaults to &quot;cloudkms.googleapis.com&quot;. */
}
</pre>
<p>The format of <b>masterkey</b> for the KMS provider type <b>kmip</b> is as follows:</p> 
<pre>{
   keyId: Optional&lt;String&gt;,
   delegated: Optional&lt;Boolean&gt;, /* If true (recommended), the KMIP server must decrypt this key. Defaults to false. */
   endpoint: Optional&lt;String&gt; /* Host with optional port. */
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
