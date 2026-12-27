---
title: "mongoc_oidc_callback_params_get_version(3)"
name: "mongoc_oidc_callback_params_get_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_get_version/"
description: "mongoc_oidc_callback_params_get_version – Return the OIDC callback API version number."
---

<pre><code>int32_t
mongoc_oidc_callback_params_get_version (const mongoc_oidc_callback_params_t *params);</code></pre><p>Return the OIDC callback API version number.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>params</b>: a mongoc_oidc_callback_params_t.</dd>
</dl><h2>RETURNS</h2>
<p>A positive integer.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_callback_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
