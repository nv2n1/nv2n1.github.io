---
title: "mongoc_client_session_get_snapshot_time(3)"
name: "mongoc_client_session_get_snapshot_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_snapshot_time/"
description: "mongoc_client_session_get_snapshot_time – Get the session's snapshot time, expressed as a BSON Timestamp with timestamp and increment components."
---

<pre><code>bool
mongoc_client_session_get_snapshot_time (const mongoc_client_session_t *session,
                                         uint32_t *timestamp,
                                         uint32_t *increment,
                                         bson_error_t *error);</code></pre><p>Get the session's snapshot time, expressed as a BSON Timestamp with timestamp and increment components. The snapshot time is either the value passed to mongoc_session_opts_set_snapshot_time() when the session was started, or the atClusterTime returned by the server on the session's first read operation ("find", "aggregate" or "distinct").</p><p>Calling this function on a session that was not started with mongoc_session_opts_set_snapshot() set to true is an error. If the session is a snapshot session but no snapshot time has been established yet (no read operation has completed and no snapshot time was configured), this function returns false without setting error.</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>timestamp</b>: A pointer to a <b>uint32_t</b> to receive the timestamp component.</li> <li><b>increment</b>: A pointer to a <b>uint32_t</b> to receive the increment component.</li> <li><b>error</b>: An optional location for a <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;, or <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>Returns true and populates <b>timestamp</b> and <b>increment</b> if the snapshot time is available. Returns false otherwise, setting <b>error</b> if the session is not a snapshot session.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
