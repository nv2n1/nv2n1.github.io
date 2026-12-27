---
title: "mongoc_session_opts_set_snapshot_time(3)"
name: "mongoc_session_opts_set_snapshot_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_set_snapshot_time/"
description: "mongoc_session_opts_set_snapshot_time – Configure the desired snapshot time for a snapshot session, expressed as a BSON Timestamp with timestamp and increment components."
---

<pre><code>void
mongoc_session_opts_set_snapshot_time (mongoc_session_opt_t *opts,
                                       uint32_t timestamp,
                                       uint32_t increment);</code></pre><p>Configure the desired snapshot time for a snapshot session, expressed as a BSON Timestamp with timestamp and increment components. When set, the session will use this snapshot time instead of determining one from the first read operation. Typically the value is obtained from mongoc_client_session_get_snapshot_time() on a previous session.</p><p>It is an error to call mongoc_client_start_session() with a snapshotTime set unless mongoc_session_opts_set_snapshot() is also set to true.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_session_opt_t.</li> <li><b>timestamp</b>: A <b>uint32_t</b> for the timestamp component.</li> <li><b>increment</b>: A <b>uint32_t</b> for the increment component.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
