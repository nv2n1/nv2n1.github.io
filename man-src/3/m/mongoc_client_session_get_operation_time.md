---
title: "mongoc_client_session_get_operation_time(3)"
name: "mongoc_client_session_get_operation_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_operation_time/"
description: "mongoc_client_session_get_operation_time – Get the session's operationTime, expressed as a BSON Timestamp with timestamp and increment components."
---

<pre><code>void
mongoc_client_session_get_operation_time (const mongoc_client_session_t *session,
                                          uint32_t *timestamp,
                                          uint32_t *increment);</code></pre><p>Get the session's operationTime, expressed as a BSON Timestamp with timestamp and increment components. If the session has not been used for any operations, the timestamp and increment are 0.</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>timestamp</b>: A pointer to a <b>uint32_t</b> to receive the timestamp component.</li> <li><b>increment</b>: A pointer to a <b>uint32_t</b> to receive the increment component.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
