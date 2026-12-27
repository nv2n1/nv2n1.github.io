---
title: "mongoc_oidc_callback_get_user_data(3)"
name: "mongoc_oidc_callback_get_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_get_user_data/"
description: "mongoc_oidc_callback_get_user_data – Return the stored pointer to user data."
---

<pre><code>void *
mongoc_oidc_callback_get_user_data (const mongoc_oidc_callback_t *callback);</code></pre><p>Return the stored pointer to user data.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>callback</b>: a mongoc_oidc_callback_t.</dd>
</dl><h2>RETURNS</h2>
<p>A pointer to user data or <b>NULL</b>.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_set_user_data()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
