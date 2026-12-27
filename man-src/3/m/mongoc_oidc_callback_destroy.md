---
title: "mongoc_oidc_callback_destroy(3)"
name: "mongoc_oidc_callback_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_destroy/"
description: "mongoc_oidc_callback_destroy – Release all resources associated with the given mongoc_oidc_callback_t object."
---

<pre><code>void
mongoc_oidc_callback_destroy (mongoc_oidc_callback_t *callback)</code></pre><p>Release all resources associated with the given mongoc_oidc_callback_t object.</p><p>Warning:</p><p>The lifetime of the object pointed to by user_data is managed the user, not by mongoc_oidc_callback_t!</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>callback</b>: a mongoc_oidc_callback_t or <b>NULL</b>.</dd>
</dl><p><b>See also:</b></p> <dl> 
<dt>•</dt> 
<dd>mongoc_oidc_callback_t</dd>
</dl>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
