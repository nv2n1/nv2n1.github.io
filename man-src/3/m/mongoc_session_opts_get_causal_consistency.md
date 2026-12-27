---
title: "mongoc_session_opts_get_causal_consistency(3)"
name: "mongoc_session_opts_get_causal_consistency"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_get_causal_consistency/"
description: "mongoc_session_opts_get_causal_consistency – Return true if this session is configured for causal consistency (the default), else false."
---

<pre><code>bool
mongoc_session_opts_get_causal_consistency (const mongoc_session_opt_t *opts);</code></pre><p>Return true if this session is configured for causal consistency (the default), else false. See mongoc_session_opts_set_causal_consistency().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_session_opt_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
