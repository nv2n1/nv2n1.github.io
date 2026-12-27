---
title: "mongoc_client_session_get_opts(3)"
name: "mongoc_client_session_get_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_opts/"
description: "mongoc_client_session_get_opts – Get a reference to the mongoc_session_opt_t with which this session was configured."
---

<pre><code>const mongoc_session_opt_t *
mongoc_client_session_get_opts (const mongoc_client_session_t *session);</code></pre><p>Get a reference to the mongoc_session_opt_t with which this session was configured.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_session_opt_t that is valid only for the lifetime of <b>session</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
