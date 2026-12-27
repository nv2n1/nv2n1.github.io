---
title: "mongoc_session_opts_get_snapshot_time(3)"
name: "mongoc_session_opts_get_snapshot_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_get_snapshot_time/"
description: "mongoc_session_opts_get_snapshot_time – Get the snapshot time previously configured with mongoc_session_opts_set_snapshot_time()."
---

<pre><code>bool
mongoc_session_opts_get_snapshot_time (const mongoc_session_opt_t *opts,
                                       uint32_t *timestamp,
                                       uint32_t *increment);</code></pre><p>Get the snapshot time previously configured with mongoc_session_opts_set_snapshot_time(). Returns false and leaves timestamp and increment unmodified if no snapshot time has been configured.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_session_opt_t.</li> <li><b>timestamp</b>: A pointer to a <b>uint32_t</b> to receive the timestamp component.</li> <li><b>increment</b>: A pointer to a <b>uint32_t</b> to receive the increment component.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
