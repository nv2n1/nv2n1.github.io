---
title: "mongoc_oidc_callback_get_fn(3)"
name: "mongoc_oidc_callback_get_fn"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_get_fn/"
description: "mongoc_oidc_callback_get_fn – Return the stored pointer to the callback function."
---

<pre><code>mongoc_oidc_callback_fn_t
mongoc_oidc_callback_get_fn (const mongoc_oidc_callback_t *callback);</code></pre><p>Return the stored pointer to the callback function.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>callback</b>: a mongoc_oidc_callback_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_oidc_callback_fn_t.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
