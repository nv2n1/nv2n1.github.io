---
title: "mongoc_transaction_opts_get_write_concern(3)"
name: "mongoc_transaction_opts_get_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_get_write_concern/"
description: "mongoc_transaction_opts_get_write_concern – Return the transaction options' mongoc_write_concern_t."
---

<pre><code>const mongoc_write_concern_t *
mongoc_transaction_opts_get_write_concern (const mongoc_transaction_opt_t *opts);</code></pre><p>Return the transaction options' mongoc_write_concern_t. See mongoc_transaction_opts_set_write_concern().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_transaction_opt_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_write_concern_t that is valid only for the lifetime of <b>opts</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
