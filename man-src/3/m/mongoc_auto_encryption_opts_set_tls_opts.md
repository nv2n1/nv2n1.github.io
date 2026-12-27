---
title: "mongoc_auto_encryption_opts_set_tls_opts(3)"
name: "mongoc_auto_encryption_opts_set_tls_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_tls_opts/"
description: "mongoc_auto_encryption_opts_set_tls_opts"
---

<pre><code>void
mongoc_auto_encryption_opts_set_tls_opts (
   mongoc_auto_encryption_opts_t *opts, const bson_t *tls_opts);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>tls_opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; mapping a Key Management Service (KMS) provider to a BSON document with TLS options.</li>
</ul><p><b>tls_opts</b> is a BSON document of the following form:</p> 
<pre>&lt;KMS provider&gt;: {
   tlsCaFile: Optional&lt;String&gt;
   tlsCertificateKeyFile: Optional&lt;String&gt;
   tlsCertificateKeyFilePassword: Optional&lt;String&gt;
}
</pre>
<p>The KMS providers <b>aws</b>, <b>azure</b>, <b>gcp</b>, and <b>kmip</b> are supported as keys in the <b>tls_opts</b> document. They may include an optional name suffix separated with a colon. Example: <b>aws:name2</b>.</p>
<p><b>tls_opts</b> maps the KMS provider name to a BSON document for TLS options.</p>
<p>The BSON document for TLS options may contain the following keys:</p> <ul> <li><b>MONGOC_URI_TLSCERTIFICATEKEYFILE</b></li> <li><b>MONGOC_URI_TLSCERTIFICATEKEYFILEPASSWORD</b></li> <li><b>MONGOC_URI_TLSCAFILE</b></li>
</ul><p>Example use</p> 
<pre>mongoc_auto_encryption_opts_t *ae_opts = mongoc_auto_encryption_opts_new();
bson_t *tls_opts = bson_new();
BCON_APPEND(tls_opts, &quot;kmip&quot;, &quot;{&quot;, MONGOC_URI_TLSCAFILE, &quot;ca1.pem&quot;, &quot;}&quot;);
BCON_APPEND(tls_opts, &quot;aws&quot;, &quot;{&quot;, MONGOC_URI_TLSCAFILE, &quot;ca2.pem&quot;, &quot;}&quot;);
mongoc_auto_encryption_opts_set_tls_opts(ae_opts, tls_opts);
</pre>
<p>See Configuring TLS &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/configuring_tls/&gt; for a description of the behavior of these options.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
