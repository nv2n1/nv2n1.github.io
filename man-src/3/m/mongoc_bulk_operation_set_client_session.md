---
title: "mongoc_bulk_operation_set_client_session(3)"
name: "mongoc_bulk_operation_set_client_session"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_set_client_session/"
description: "mongoc_bulk_operation_set_client_session – Sets an explicit client session to use for the bulk operation."
---

<pre><code>void
mongoc_bulk_operation_set_client_session (
  mongoc_bulk_operation_t *bulk,
  mongoc_client_session_t *client_session);</code></pre><p>Sets an explicit client session to use for the bulk operation.</p><p>It is an error to use a session for unacknowledged writes.</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>client_session</b>: A mongoc_client_session_t. Must be derived from the same mongoc_client_t as <b>bulk</b>.</li>
</ul><p><b>See also:</b></p> <pre>mongoc_client_start_session()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
