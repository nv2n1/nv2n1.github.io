---
title: "mongoc_client_session_in_transaction(3)"
name: "mongoc_client_session_in_transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_in_transaction/"
description: "mongoc_client_session_in_transaction – Check whether a multi-document transaction is in progress for this session."
---

<pre><code>bool
mongoc_client_session_in_transaction (const mongoc_client_session_t *session);</code></pre><p>Check whether a multi-document transaction is in progress for this session.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURN</h2>
<p>Returns true if a transaction was started and has not been committed or aborted, otherwise <b>false</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
