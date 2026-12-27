---
title: "mongoc_transaction_opts_get_read_prefs(3)"
name: "mongoc_transaction_opts_get_read_prefs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_get_read_prefs/"
description: "mongoc_transaction_opts_get_read_prefs – Return the transaction options' mongoc_read_prefs_t."
---

<pre><code>const mongoc_read_prefs_t *
mongoc_transaction_opts_get_read_prefs (const mongoc_transaction_opt_t *opts);</code></pre><p>Return the transaction options' mongoc_read_prefs_t. See mongoc_transaction_opts_set_read_prefs().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_transaction_opt_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_read_prefs_t that is valid only for the lifetime of <b>opts</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
