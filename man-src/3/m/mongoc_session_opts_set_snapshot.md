---
title: "mongoc_session_opts_set_snapshot(3)"
name: "mongoc_session_opts_set_snapshot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_set_snapshot/"
description: "mongoc_session_opts_set_snapshot – Configure snapshot reads for a session."
---

<pre><code>void
mongoc_session_opts_set_snapshot (mongoc_session_opt_t *opts,
                                  bool snapshot);</code></pre><p>Configure snapshot reads for a session. If true (false by default), each read operation in the session will be sent with a "snapshot" level read concern. After the first read operation ("find", "aggregate" or "distinct"), subsequent read operations will read from the same point in time as the first read operation. Set to true to enable snapshot reads. See the official documentation for Read Concern "snapshot" &lt;https://www.mongodb.com/docs/manual/reference/read-concern-snapshot/&gt;.</p><p>Snapshot reads and causal consistency are mutually exclusive. Attempting to set both to true will result in an error. See mongoc_session_opts_set_causal_consistency().</p><p>Snapshot reads can only be used on MongoDB server version 5.0 and later and cannot be used during a transaction. A write operation in a snapshot-enabled session will also result in an error.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_session_opt_t.</li> <li><b>snapshot</b>: True or false.</li>
</ul><h2>EXAMPLE</h2> 
<pre>mongoc_client_t *client;
mongoc_session_opt_t *session_opts;
mongoc_client_session_t *client_session;
mongoc_collection_t *collection;
bson_t query_opts = BSON_INITIALIZER;
bson_t filter = BSON_INITIALIZER;
bson_t pipeline = BSON_INITIALIZER;
client = mongoc_client_new (&quot;mongodb://example/?appname=session-opts-example&quot;);
mongoc_client_set_error_api (client, MONGOC_ERROR_API_VERSION_2);
session_opts = mongoc_session_opts_new ();
mongoc_session_opts_set_snapshot (session_opts, true);
client_session = mongoc_client_start_session (client, session_opts, &amp;error);
mongoc_session_opts_destroy (session_opts);
if (!client_session) {
   fprintf (stderr, &quot;Failed to start session: %s\n&quot;, error.message);
   abort ();
}
collection = mongoc_client_get_collection (client, &quot;test&quot;, &quot;collection&quot;);
r = mongoc_client_session_append (client_session, &amp;find_opts, &amp;error);
if (!r) {
   fprintf (stderr, &quot;mongoc_client_session_append failed: %s\n&quot;, error.message);
   abort ();
}
/* First read operation will set the snapshot time for subsequent reads. */
cursor = mongoc_collection_find_with_opts (collection, filter, &amp;query_opts, NULL);
/* Subsequent read operations will automatically read from the same point
 * in time as the first read operation. */
cursor = mongoc_collection_aggregate (collection, MONGOC_QUERY_NONE, pipeline, &amp;query_opts, NULL);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
