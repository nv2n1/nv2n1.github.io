---
title: "mongoc_transaction_opts_get_max_commit_time_ms(3)"
name: "mongoc_transaction_opts_get_max_commit_time_ms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_get_max_commit_time_ms/"
description: "mongoc_transaction_opts_get_max_commit_time_ms – Return the transaction options' max commit time, in milliseconds."
---

<pre><code>int64_t
mongoc_transaction_opts_get_max_commit_time_ms (const mongoc_transaction_opt_t *opts);</code></pre><p>Return the transaction options' max commit time, in milliseconds. See mongoc_transaction_opts_set_max_commit_time_ms().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_transaction_opt_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
