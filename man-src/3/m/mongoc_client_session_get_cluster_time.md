---
title: "mongoc_client_session_get_cluster_time(3)"
name: "mongoc_client_session_get_cluster_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_get_cluster_time/"
description: "mongoc_client_session_get_cluster_time – Get the session's clusterTime as a BSON document."
---

<pre><code>const bson_t *
mongoc_client_session_get_cluster_time (const mongoc_client_session_t *session);</code></pre><p>Get the session's clusterTime as a BSON document.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>session</b>: A mongoc_client_session_t.</dd>
</dl><h2>RETURNS</h2>
<p>If the session has not been used for any operation and mongoc_client_session_advance_cluster_time() has not been called, a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that is valid only for the lifetime of <b>session</b>. Otherwise, <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
