---
title: "mongoc_oidc_callback_set_user_data(3)"
name: "mongoc_oidc_callback_set_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_set_user_data/"
description: "mongoc_oidc_callback_set_user_data – Store the provided pointer to user data."
---

<pre><code>void
mongoc_oidc_callback_set_user_data (mongoc_oidc_callback_t *callback, void *user_data);</code></pre><p>Store the provided pointer to user data.</p><p>Warning:</p><p>The lifetime of the object pointed to by user_data is managed the user, not by mongoc_oidc_callback_t!</p><h2>PARAMETERS</h2> <ul> <li><b>callback</b>: a mongoc_oidc_callback_t.</li> <li><b>user_data</b>: a pointer to user data or <b>NULL</b>.</li>
</ul><p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_get_user_data()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
