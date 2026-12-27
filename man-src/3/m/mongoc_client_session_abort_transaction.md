---
title: "mongoc_client_session_abort_transaction(3)"
name: "mongoc_client_session_abort_transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_abort_transaction/"
description: "mongoc_client_session_abort_transaction – Abort a multi-document transaction."
---

<pre><code>bool
mongoc_client_session_abort_transaction (mongoc_client_session_t *session,
                                         bson_error_t *error);</code></pre><p>Abort a multi-document transaction.</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>RETURN</h2>
<p>Returns true if the transaction was aborted. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments, such as a session with no transaction in progress. Network or server errors are ignored.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
