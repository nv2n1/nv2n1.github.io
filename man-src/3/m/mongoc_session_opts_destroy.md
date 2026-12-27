---
title: "mongoc_session_opts_destroy(3)"
name: "mongoc_session_opts_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_destroy/"
description: "mongoc_session_opts_destroy – Free a mongoc_session_opt_t."
---

<pre><code>void
mongoc_session_opts_destroy (mongoc_session_opt_t *opts);</code></pre><p>Free a mongoc_session_opt_t. Does nothing if opts is NULL.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_session_opt_t.</dd>
</dl><h2>EXAMPLE</h2>
<p>See the example code for mongoc_session_opts_set_causal_consistency().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
