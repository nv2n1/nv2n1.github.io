---
title: "mongoc_oidc_callback_new_with_user_data(3)"
name: "mongoc_oidc_callback_new_with_user_data"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_new_with_user_data/"
description: "mongoc_oidc_callback_new_with_user_data – Create a new mongoc_oidc_callback_t object which stores the provided OIDC callback function and pointer to user data."
---

<pre><code>mongoc_oidc_callback_t *
mongoc_oidc_callback_new_with_user_data (mongoc_oidc_callback_fn_t fn, void *user_data)</code></pre><p>Create a new mongoc_oidc_callback_t object which stores the provided OIDC callback function and pointer to user data.</p><p>Warning:</p><p>The lifetime of the object pointed to by user_data is managed the user, not by mongoc_oidc_callback_t!</p><h2>PARAMETERS</h2> <ul> <li><b>fn</b>: a mongoc_oidc_callback_fn_t. Must not be <b>NULL</b>.</li> <li><b>user_data</b>: a pointer to user data or <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>A new mongoc_oidc_callback_t that must be freed with mongoc_oidc_callback_destroy(), or <b>NULL</b> when an invalid argument was given.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_new()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
