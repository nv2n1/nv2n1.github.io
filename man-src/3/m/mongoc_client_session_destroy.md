---
title: "mongoc_client_session_destroy(3)"
name: "mongoc_client_session_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_destroy/"
description: "mongoc_client_session_destroy – End a session, returning its session id to the pool, and free all client resources associated with the session."
---

<pre><code>void
mongoc_client_session_destroy (mongoc_client_session_t *session);</code></pre><p>End a session, returning its session id to the pool, and free all client resources associated with the session. If a multi-document transaction is in progress, abort it. Does nothing if session is NULL.</p><p>See the example code for mongoc_client_session_t.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
