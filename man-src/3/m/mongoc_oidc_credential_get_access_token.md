---
title: "mongoc_oidc_credential_get_access_token(3)"
name: "mongoc_oidc_credential_get_access_token"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_credential_get_access_token/"
description: "mongoc_oidc_credential_get_access_token – Return the access token stored in the mongoc_oidc_credential_t object."
---

<pre><code>const char *
mongoc_oidc_credential_get_access_token (const mongoc_oidc_credential_t *cred);</code></pre><p>Return the access token stored in the mongoc_oidc_credential_t object.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cred</b>: a mongoc_oidc_credential_t.</dd>
</dl><h2>RETURNS</h2>
<p>A string which must not be modified or freed.</p> <h2>LIFECYCLE</h2>
<p>The string is only valid for the lifetime of the mongoc_oidc_credential_t object.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_credential_t</li> <li>mongoc_oidc_callback_fn_t</li> <li>mongoc_oidc_credential_new()</li> <li>mongoc_oidc_credential_new_with_expires_in()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
