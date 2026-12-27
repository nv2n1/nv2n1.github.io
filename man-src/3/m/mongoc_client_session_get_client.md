---
title: "mongoc_client_session_get_client(3)"
name: "mongoc_client_session_get_client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_client/"
description: "mongoc_client_session_get_client – Returns the mongoc_client_t from which this session was created."
---

<pre><code>mongoc_client_t *
mongoc_client_session_get_client (const mongoc_client_session_t *session);</code></pre><p>Returns the mongoc_client_t from which this session was created. See mongoc_client_start_session().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_client_t that should not be freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
