---
title: "mongoc_client_session_get_server_id(3)"
name: "mongoc_client_session_get_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_server_id/"
description: "mongoc_client_session_get_server_id – Get the \"server ID\" of the mongos this mongoc_client_session_t is pinned to."
---

<pre><code>uint32_t
mongoc_client_session_get_server_id (const mongoc_client_session_t *session);</code></pre><p>Get the "server ID" of the mongos this mongoc_client_session_t is pinned to.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>A server ID or <b>0</b> if this mongoc_client_session_t is not pinned.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
