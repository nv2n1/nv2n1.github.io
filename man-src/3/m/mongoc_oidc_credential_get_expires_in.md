---
title: "mongoc_oidc_credential_get_expires_in(3)"
name: "mongoc_oidc_credential_get_expires_in"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_credential_get_expires_in/"
description: "mongoc_oidc_credential_get_expires_in – Return the optional expiry duration (in milliseconds) for the access token stored in mongoc_oidc_credential_t."
---

<pre><code>const int64_t *
mongoc_oidc_credential_get_expires_in (const mongoc_oidc_credential_t *cred);</code></pre><p>Return the optional expiry duration (in milliseconds) for the access token stored in mongoc_oidc_credential_t.</p><p>Important:</p><p>An unset value is interpreted as an infinite expiry duration.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cred</b>: a mongoc_oidc_credential_t.</dd>
</dl><h2>RETURNS</h2>
<p>The expiry duration (in milliseconds), or <b>NULL</b> when unset.</p> <h2>LIFECYCLE</h2>
<p>The pointed-to <b>int64_t</b> is only valid for the lifetime of the mongoc_oidc_credential_t object.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_credential_t</li> <li>mongoc_oidc_credential_new_with_expires_in()</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
