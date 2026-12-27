---
title: "mongoc_auto_encryption_opts_new(3)"
name: "mongoc_auto_encryption_opts_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_new/"
description: "mongoc_auto_encryption_opts_new – Create a new mongoc_auto_encryption_opts_t."
---

<pre><code>mongoc_auto_encryption_opts_t *
mongoc_auto_encryption_opts_new (void);</code></pre><p>Create a new mongoc_auto_encryption_opts_t.</p><p>Caller must set the required options:</p><ul> <li>mongoc_auto_encryption_opts_set_keyvault_namespace()</li> <li>mongoc_auto_encryption_opts_set_kms_providers()</li>
</ul><p>Caller may set optionally set the following:</p><ul> <li>mongoc_auto_encryption_opts_set_keyvault_client()</li> <li>mongoc_auto_encryption_opts_set_schema_map()</li> <li>mongoc_auto_encryption_opts_set_bypass_auto_encryption()</li> <li>mongoc_auto_encryption_opts_set_extra()</li>
</ul><p>This options struct is used to enable auto encryption with mongoc_client_enable_auto_encryption().</p><h2>RETURNS</h2>
<p>A new mongoc_auto_encryption_opts_t, which must be destroyed with mongoc_auto_encryption_opts_destroy().</p>
<p><b>See also:</b></p> <pre>mongoc_auto_encryption_opts_destroy()</pre>

<pre>mongoc_client_enable_auto_encryption()</pre>

<pre>In-Use Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
