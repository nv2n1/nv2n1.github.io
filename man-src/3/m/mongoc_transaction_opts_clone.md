---
title: "mongoc_transaction_opts_clone(3)"
name: "mongoc_transaction_opts_clone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_clone/"
description: "mongoc_transaction_opts_clone – Create a copy of a transaction options struct."
---

<pre><code>mongoc_transaction_opt_t *
mongoc_transaction_opts_clone (const mongoc_transaction_opt_t *opts);</code></pre><p>Create a copy of a transaction options struct.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_transaction_opt_t.</dd>
</dl><h2>RETURNS</h2>
<p>A new mongoc_transaction_opt_t that must be freed with mongoc_transaction_opts_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
