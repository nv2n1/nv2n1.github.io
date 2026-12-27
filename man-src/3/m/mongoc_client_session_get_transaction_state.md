---
title: "mongoc_client_session_get_transaction_state(3)"
name: "mongoc_client_session_get_transaction_state"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_transaction_state/"
description: "mongoc_client_session_get_transaction_state – Returns the current transaction state for this session."
---

<pre><code>mongoc_transaction_state_t
mongoc_client_session_get_transaction_state (const mongoc_client_session_t *session);</code></pre><p>Returns the current transaction state for this session.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURN</h2>
<p>Returns a mongoc_transaction_state_t that represents the current transaction state.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
