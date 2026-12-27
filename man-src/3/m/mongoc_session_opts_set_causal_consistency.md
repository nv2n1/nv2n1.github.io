---
title: "mongoc_session_opts_set_causal_consistency(3)"
name: "mongoc_session_opts_set_causal_consistency"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_set_causal_consistency/"
description: "mongoc_session_opts_set_causal_consistency – Configure causal consistency in a session."
---

<pre><code>void
mongoc_session_opts_set_causal_consistency (mongoc_session_opt_t *opts,
                                            bool causal_consistency);</code></pre><p>Configure causal consistency in a session. If true (the default), each operation in the session will be causally ordered after the previous read or write operation. Set to false to disable causal consistency. See the MongoDB Manual Entry for Causal Consistency &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;.</p><p>Causal consistency and snapshot reads are mutually exclusive. Attempting to set both to true will result in an error. See mongoc_session_opts_set_snapshot().</p><p>Unacknowledged writes are not causally consistent. If you execute a write operation with a mongoc_write_concern_t on which you have called mongoc_write_concern_set_w() with a value of 0, the write does not participate in causal consistency.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_session_opt_t.</li> <li><b>causal_consistency</b>: True or false.</li>
</ul><h2>EXAMPLE</h2> 
<pre>mongoc_client_t *client;
mongoc_session_opt_t *session_opts;
mongoc_client_session_t *client_session;
mongoc_collection_t *collection;
bson_t insert_opts = BSON_INITIALIZER;
bson_t *doc;
bson_error_t error;
bool r;
client = mongoc_client_new (&quot;mongodb://example/?appname=session-opts-example&quot;);
mongoc_client_set_error_api (client, 2);
session_opts = mongoc_session_opts_new ();
mongoc_session_opts_set_causal_consistency (session_opts, false);
client_session = mongoc_client_start_session (client, session_opts, &amp;error);
mongoc_session_opts_destroy (session_opts);
if (!client_session) {
   fprintf (stderr, &quot;Failed to start session: %s\n&quot;, error.message);
   abort ();
}
collection = mongoc_client_get_collection (client, &quot;test&quot;, &quot;collection&quot;);
doc = BCON_NEW (&quot;_id&quot;, BCON_INT32 (1));
r = mongoc_client_session_append (client_session, &amp;insert_opts, NULL);
if (!r) {
   fprintf (stderr, &quot;mongoc_client_session_append failed: %s\n&quot;, error.message);
   abort ();
}
r = mongoc_collection_insert_one (
   collection, doc, &amp;insert_opts, NULL /* reply */, &amp;error);
if (!r) {
   fprintf (stderr, &quot;Insert failed: %s\n&quot;, error.message);
   abort ();
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
