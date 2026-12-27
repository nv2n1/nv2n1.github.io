---
title: "mongoc_auto_encryption_opts_set_bypass_auto_encryption(3)"
name: "mongoc_auto_encryption_opts_set_bypass_auto_encryption"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_bypass_auto_encryption/"
description: "mongoc_auto_encryption_opts_set_bypass_auto_encryption"
---

<pre><code>void
mongoc_auto_encryption_opts_set_bypass_auto_encryption (
   mongoc_auto_encryption_opts_t *opts, bool bypass_auto_encryption);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>bypass_auto_encryption</b>: A boolean. If true, a mongoc_client_t configured with mongoc_client_enable_auto_encryption() will only perform automatic decryption (not encryption).</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
