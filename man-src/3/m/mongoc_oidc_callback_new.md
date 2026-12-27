---
title: "mongoc_oidc_callback_new(3)"
name: "mongoc_oidc_callback_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_new/"
description: "mongoc_oidc_callback_new – Create a new mongoc_oidc_callback_t object which stores the provided OIDC callback function."
---

<pre><code>mongoc_oidc_callback_t *
mongoc_oidc_callback_new (mongoc_oidc_callback_fn_t fn)</code></pre><p>Create a new mongoc_oidc_callback_t object which stores the provided OIDC callback function.</p><p>Equivalent to calling mongoc_oidc_callback_new_with_user_data() with user_data set to NULL.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>fn</b>: a mongoc_oidc_callback_fn_t. Must not be <b>NULL</b>.</dd>
</dl><h2>RETURNS</h2>
<p>A new mongoc_oidc_callback_t that must be freed with mongoc_oidc_callback_destroy(), or <b>NULL</b> when an invalid argument was given.</p>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_new_with_user_data()</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
