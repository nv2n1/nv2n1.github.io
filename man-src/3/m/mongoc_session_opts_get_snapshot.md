---
title: "mongoc_session_opts_get_snapshot(3)"
name: "mongoc_session_opts_get_snapshot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_get_snapshot/"
description: "mongoc_session_opts_get_snapshot – Return true if this session is configured for snapshot reads, false by default."
---

<pre><code>bool
mongoc_session_opts_get_snapshot (const mongoc_session_opt_t *opts);</code></pre><p>Return true if this session is configured for snapshot reads, false by default. See mongoc_session_opts_set_snapshot().</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opts</b>: A mongoc_session_opt_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
