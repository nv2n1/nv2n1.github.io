---
title: "mongoc_oidc_callback_params_get_username(3)"
name: "mongoc_oidc_callback_params_get_username"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_get_username/"
description: "mongoc_oidc_callback_params_get_username – Return the username component of the URI of an associated mongoc_client_t or mongoc_client_pool_t object."
---

<pre><code>const char *
mongoc_oidc_callback_params_get_username (const mongoc_oidc_callback_params_t *params);</code></pre><p>Return the username component of the URI of an associated mongoc_client_t or mongoc_client_pool_t object.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: a mongoc_oidc_callback_params_t.</dd>
</dl><h2>RETURNS</h2>
<p>A string which must not be modified or freed, or <b>NULL</b>.</p> <h2>LIFECYCLE</h2>
<p>The string is only valid for the duration of the invocation of the OIDC callback function.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_callback_t</li> <li>mongoc_uri_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
