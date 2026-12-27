---
title: "mongoc_oidc_callback_params_cancel_with_timeout(3)"
name: "mongoc_oidc_callback_params_cancel_with_timeout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_cancel_with_timeout/"
description: "mongoc_oidc_callback_params_cancel_with_timeout – Set the out parameter indicating cancellation of the callback function due to a timeout instead of an error."
---

<pre><code>mongoc_oidc_credential_t *
mongoc_oidc_callback_params_cancel_with_timeout (mongoc_oidc_callback_params_t *params);</code></pre><p>Set the out parameter indicating cancellation of the callback function due to a timeout instead of an error.</p><p>Note:</p><p>If the callback function returns a not-null value, the value of this out parameter is ignored.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: a mongoc_oidc_callback_params_t.</dd>
</dl><h2>RETURNS</h2>
<p><b>NULL</b>.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_callback_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
