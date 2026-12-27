---
title: "mongoc_session_opts_get_default_transaction_opts(3)"
name: "mongoc_session_opts_get_default_transaction_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_get_default_transaction_opts/"
description: "mongoc_session_opts_get_default_transaction_opts – The default options for transactions started with this session."
---

<pre><code>const mongoc_transaction_opt_t *
mongoc_session_opts_get_default_transaction_opts (const mongoc_session_opt_t *opts);</code></pre><p>The default options for transactions started with this session. See mongoc_session_opts_set_default_transaction_opts().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_session_opt_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_transaction_opt_t that is valid only for the lifetime of <b>opts</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
