---
title: "mongoc_session_opts_get_transaction_opts(3)"
name: "mongoc_session_opts_get_transaction_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_get_transaction_opts/"
description: "mongoc_session_opts_get_transaction_opts – The options for the current transaction started with this session."
---

<pre><code>mongoc_transaction_opt_t *
mongoc_session_opts_get_transaction_opts (
   const mongoc_client_session_t *session);</code></pre><p>The options for the current transaction started with this session.</p><p>If this session is not in a transaction, then the returned value is NULL. See mongoc_client_session_in_transaction().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>If the session is in a transaction, a new mongoc_transaction_opt_t that must be freed with mongoc_transaction_opts_destroy(). Otherwise, <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
