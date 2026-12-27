---
title: "mongoc_client_session_advance_operation_time(3)"
name: "mongoc_client_session_advance_operation_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_advance_operation_time/"
description: "mongoc_client_session_advance_operation_time – Advance the session's operation time, expressed as a BSON Timestamp with timestamp and increment components."
---

<pre><code>void
mongoc_client_session_advance_operation_time (mongoc_client_session_t *session,
                                              uint32_t timestamp,
                                              uint32_t increment);</code></pre><p>Advance the session's operation time, expressed as a BSON Timestamp with timestamp and increment components. Has an effect only if the new operation time is greater than the session's current operation time.</p><p>Use mongoc_client_session_advance_operation_time() and mongoc_client_session_advance_cluster_time() to copy the operationTime and clusterTime from another session, ensuring subsequent operations in this session are causally consistent with the last operation in the other session</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>timestamp</b>: The new operationTime's timestamp component.</li> <li><b>increment</b>: The new operationTime's increment component.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
