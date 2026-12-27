---
title: "mongoc_client_encryption_opts_set_key_expiration(3)"
name: "mongoc_client_encryption_opts_set_key_expiration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_opts_set_key_expiration/"
description: "mongoc_client_encryption_opts_set_key_expiration"
---

<pre><code>void
mongoc_client_encryption_opts_set_key_expiration (
   mongoc_client_encryption_opts_t *opts, uint64_t cache_expiration_ms);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_client_encryption_opts_t</li> <li><b>cache_expiration_ms</b>: The data encryption key cache expiration time in milliseconds. Defaults to 60,000. 0 means &quot;never expire&quot;.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_encryption_new()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
