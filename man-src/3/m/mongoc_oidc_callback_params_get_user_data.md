---
title: "mongoc_oidc_callback_params_get_user_data(3)"
name: "mongoc_oidc_callback_params_get_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_get_user_data/"
description: "mongoc_oidc_callback_params_get_user_data – Return the pointer to user data which was stored by an associated mongoc_oidc_callback_t object."
---

<pre><code>void *
mongoc_oidc_callback_params_get_user_data (const mongoc_oidc_callback_params_t *params);</code></pre><p>Return the pointer to user data which was stored by an associated mongoc_oidc_callback_t object.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: a mongoc_oidc_callback_params_t.</dd>
</dl><h2>RETURNS</h2>
<p>A pointer to user data or <b>NULL</b>.</p> <h2>LIFECYCLE</h2>
<p>The lifetime of the object pointed to by <b>user_data</b> is managed the user.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_set_user_data()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
