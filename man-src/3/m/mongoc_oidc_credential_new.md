---
title: "mongoc_oidc_credential_new(3)"
name: "mongoc_oidc_credential_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_credential_new/"
description: "mongoc_oidc_credential_new – Create a new mongoc_oidc_credential_t object which stores a copy of the provided OIDC access token with an infinite expiry duration."
---

<pre><code>mongoc_oidc_credential_t *
mongoc_oidc_credential_new (const char *access_token)</code></pre><p>Create a new mongoc_oidc_credential_t object which stores a copy of the provided OIDC access token with an infinite expiry duration.</p><p>To set a finite expiry duration, use mongoc_oidc_credential_new_with_expires_in().</p><p>Warning:</p><p>access_token is NOT directly validated by the driver.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>access_token</b>: an OIDC access token. Must not be <b>NULL</b>.</dd>
</dl><h2>RETURNS</h2>
<p>A new mongoc_oidc_credential_t that must be freed with mongoc_oidc_credential_destroy(), or <b>NULL</b> when an invalid argument was given.</p>
<p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>mongoc_oidc_credential_t</dd>
</dl>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
