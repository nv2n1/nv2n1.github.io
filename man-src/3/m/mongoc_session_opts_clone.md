---
title: "mongoc_session_opts_clone(3)"
name: "mongoc_session_opts_clone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_clone/"
description: "mongoc_session_opts_clone – Create a copy of a session options struct."
---

<pre><code>mongoc_session_opt_t *
mongoc_session_opts_clone (const mongoc_session_opt_t *opts);</code></pre><p>Create a copy of a session options struct.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_session_opt_t.</dd>
</dl><h2>RETURNS</h2>
<p>A new mongoc_session_opt_t that must be freed with mongoc_session_opts_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
