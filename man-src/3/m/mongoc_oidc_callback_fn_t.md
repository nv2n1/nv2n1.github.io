---
title: "mongoc_oidc_callback_fn_t(3)"
name: "mongoc_oidc_callback_fn_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_fn_t/"
description: "mongoc_oidc_callback_fn_t – The type of the function pointer stored by mongoc_oidc_callback_t."
---

<pre><code>typedef mongoc_oidc_credential_t *(*mongoc_oidc_callback_fn_t) (mongoc_oidc_callback_params_t *params);</code></pre><p>The type of the function pointer stored by mongoc_oidc_callback_t.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: A mongoc_oidc_callback_params_t object representing in/out parameters of a mongoc_oidc_callback_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_oidc_credential_t object created with mongoc_oidc_credential_new(), or <b>NULL</b> to indicate an error or timeout.</p> <ul> <li>The function MUST return a mongoc_oidc_credential_t object to indicate success.</li> <li>The function MUST return <b>NULL</b> to indicate an error.</li> <li>The function MUST call mongoc_oidc_callback_params_cancel_with_timeout() before returning <b>NULL</b> to indicate a timeout instead of an error.</li>
</ul><p>The <b>cancel_with_timeout</b> out parameter is ignored if the return value is not <b>NULL</b>.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_credential_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
