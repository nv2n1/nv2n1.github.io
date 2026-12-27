---
title: "mongoc_collection_estimated_document_count(3)"
name: "mongoc_collection_estimated_document_count"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_estimated_document_count/"
description: "mongoc_collection_estimated_document_count – This functions executes a count query on collection."
---

<pre><code>int64_t
mongoc_collection_estimated_document_count (mongoc_collection_t *collection,
                                            const bson_t *opts,
                                            const mongoc_read_prefs_t *read_prefs,
                                            bson_t *reply,
                                            bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;, <b>NULL</b> to ignore.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t or <b>NULL</b>.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>readConcern</b>: Construct a mongoc_read_concern_t and use mongoc_read_concern_append() to add the read concern to <b>opts</b>. See the example code for mongoc_client_read_command_with_opts(). Read concern requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><ul> <li><b>skip</b>: An int specifying how many documents matching the <b>query</b> should be skipped before counting.</li> <li><b>limit</b>: An int specifying the maximum number of documents to count.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Requires MongoDB 4.4 or later.</li>
</ul><p>For a list of all options, see the MongoDB Manual entry on the count command &lt;https://www.mongodb.com/docs/manual/reference/command/count/&gt;.</p> <h2>DESCRIPTION</h2>
<p>This functions executes a count query on <b>collection</b>. In contrast with mongoc_collection_count_documents(), the count returned is <i>not</i> guaranteed to be accurate.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h3>Behavior</h3>
<p>This method is implemented using the count &lt;https://www.mongodb.com/docs/manual/reference/command/count/&gt; command. Due to an oversight in versions 5.0.0-5.0.8 of MongoDB, the <b>count</b> command was not included in version &quot;1&quot; of the Stable API. Applications using this method with the Stable API are recommended to upgrade their server version to 5.0.9+ or disable strict mode (via :symbol:`mongoc_server_api_strict()) to avoid encountering errors.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>-1 on failure, otherwise the number of documents counted.</p> <h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
static void
print_count (mongoc_collection_t *collection, bson_t *query)
{
   bson_error_t error;
   int64_t count;
   bson_t* opts = BCON_NEW (&quot;skip&quot;, BCON_INT64(5));
   count = mongoc_collection_estimated_document_count (
      collection, opts, NULL, NULL, &amp;error);
   bson_destroy (opts);
   if (count &lt; 0) {
      fprintf (stderr, &quot;Count failed: %s\n&quot;, error.message);
   } else {
      printf (&quot;%&quot; PRId64 &quot; documents counted.\n&quot;, count);
   }
}
</pre>
<p><b>See also:</b></p> <pre>mongoc_collection_count_documents()
Count: Behavior &lt;https://www.mongodb.com/docs/manual/reference/command/count/#behavior&gt; in the MongoDB Manual</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
