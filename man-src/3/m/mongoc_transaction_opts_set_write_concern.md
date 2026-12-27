---
title: "mongoc_transaction_opts_set_write_concern(3)"
name: "mongoc_transaction_opts_set_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_transaction_opts_set_write_concern/"
description: "mongoc_transaction_opts_set_write_concern – Configure the transaction's write concern."
---

<pre><code>void
mongoc_transaction_opts_set_write_concern (mongoc_transaction_opt_t *opts,
                                           const mongoc_write_concern_t *write_concern);</code></pre><p>Configure the transaction's write concern. The argument is copied into the struct and can be freed after calling this function.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_transaction_opt_t.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
