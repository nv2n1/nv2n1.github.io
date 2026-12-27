---
title: "mongoc_client_session_advance_cluster_time(3)"
name: "mongoc_client_session_advance_cluster_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_advance_cluster_time/"
description: "mongoc_client_session_advance_cluster_time – Advance the cluster time for a session."
---

<pre><code>void
mongoc_client_session_advance_cluster_time (mongoc_client_session_t *session,
                                            const bson_t *cluster_time);</code></pre><p>Advance the cluster time for a session. Has an effect only if the new cluster time is greater than the session's current cluster time.</p><p>Use mongoc_client_session_advance_operation_time() and mongoc_client_session_advance_cluster_time() to copy the operationTime and clusterTime from another session, ensuring subsequent operations in this session are causally consistent with the last operation in the other session</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>cluster_time</b>: The session's new cluster time, as a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; like {&quot;cluster time&quot;: &lt;timestamp&gt;}.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
