---
title: "mongoc_transaction_opts_set_max_commit_time_ms(3)"
name: "mongoc_transaction_opts_set_max_commit_time_ms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_set_max_commit_time_ms/"
description: "mongoc_transaction_opts_set_max_commit_time_ms – Configure the transaction's max commit time, in milliseconds."
---

<pre><code>void
mongoc_transaction_opts_set_max_commit_time_ms (mongoc_transaction_opt_t *opts,
                                                int64_t max_commit_time_ms);</code></pre><p>Configure the transaction's max commit time, in milliseconds.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_transaction_opt_t.</li> <li><b>int64_t</b>: Timeout for commitTransaction, in milliseconds.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
