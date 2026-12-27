---
title: "mongoc_auto_encryption_opts_set_bypass_query_analysis(3)"
name: "mongoc_auto_encryption_opts_set_bypass_query_analysis"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_bypass_query_analysis/"
description: "mongoc_auto_encryption_opts_set_bypass_query_analysis – Added in version 1.22.0."
---

<pre><code>void
mongoc_auto_encryption_opts_set_bypass_query_analysis (
   mongoc_auto_encryption_opts_t *opts, bool bypass_query_analysis);</code></pre><p>Added in version 1.22.0.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: The mongoc_auto_encryption_opts_t</li> <li><b>bypass_query_analysis</b>: A boolean.</li>
</ul><p><b>bypass_query_analysis</b> disables automatic analysis of outgoing commands. <b>bypass_query_analysis</b> is useful for encrypting indexed fields without the <b>crypt_shared</b> library or <b>mongocryptd</b> process. Set <b>bypass_query_analysis</b> to true to use explicit encryption on indexed fields.</p>
<p><b>See also:</b></p> <pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
