---
title: "mongoc_collection_find_with_opts(3)"
name: "mongoc_collection_find_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_find_with_opts/"
description: "mongoc_collection_find_with_opts – Query on collection, passing arbitrary query options to the server in opts."
---

<pre><code>mongoc_cursor_t *
mongoc_collection_find_with_opts (mongoc_collection_t *collection,
                                  const bson_t *filter,
                                  const bson_t *opts,
                                  const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>filter</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to execute.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; query options, including sort order and which fields to return. Can be <b>NULL</b>.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Query on <b>collection</b>, passing arbitrary query options to the server in <b>opts</b>.</p>
<p>To target a specific server, include an integer &quot;serverId&quot; field in <b>opts</b> with an id obtained first by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</p>
<p>Read preferences, read concern, and collation can be overridden by various sources. In a transaction, read concern and write concern are prohibited in <b>opts</b> and the read preference must be primary or NULL. The highest-priority sources for these options are listed first in the following table. No write concern is applied.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Read Preferences</td> <td style="border-right-style: solid;">Read Concern</td> <td>Collation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>read_prefs</b></td> <td style="border-right-style: solid;"><b>opts</b></td> <td><b>opts</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Transaction</td> <td style="border-right-style: solid;">Transaction</td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>collection</b></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<p>See the example for transactions and for the &quot;distinct&quot; command with opts.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>RETURNS</h2>
<p>This function returns a newly allocated mongoc_cursor_t that should be freed with mongoc_cursor_destroy() when no longer in use. The returned mongoc_cursor_t is never <b>NULL</b>, even on error. The user must call mongoc_cursor_next() on the returned mongoc_cursor_t to execute the initial command.</p>
<p>Cursor errors can be checked with mongoc_cursor_error_document(). It always fills out the <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; if an error occurred, and optionally includes a server reply document if the error occurred server-side.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><h2>EXAMPLES</h2>
<p>Print First Ten Documents in a Collection</p> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
static void
print_ten_documents (mongoc_collection_t *collection)
{
   bson_t *filter;
   bson_t *opts;
   mongoc_cursor_t *cursor;
   bson_error_t error;
   const bson_t *doc;
   char *str;
   /* filter by &quot;foo&quot;: 1, order by &quot;bar&quot; descending */
   filter = BCON_NEW (&quot;foo&quot;, BCON_INT32 (1));
   opts = BCON_NEW (
      &quot;limit&quot;, BCON_INT64 (10), &quot;sort&quot;, &quot;{&quot;, &quot;bar&quot;, BCON_INT32 (-1), &quot;}&quot;);
   cursor = mongoc_collection_find_with_opts (collection, filter, opts, NULL);
   while (mongoc_cursor_next (cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json (doc, NULL);
      printf (&quot;%s\n&quot;, str);
      bson_free (str);
   }
   if (mongoc_cursor_error (cursor, &amp;error)) {
      fprintf (stderr, &quot;An error occurred: %s\n&quot;, error.message);
   }
   mongoc_cursor_destroy (cursor);
   bson_destroy (filter);
   bson_destroy (opts);
}
</pre>
<p>More examples of modifying the query with <b>opts</b>:</p> 
<pre>bson_t *filter;
bson_t *opts;
mongoc_read_prefs_t *read_prefs;
filter = BCON_NEW (&quot;foo&quot;, BCON_INT32 (1));
/* Include &quot;field_name_one&quot; and &quot;field_name_two&quot; in &quot;projection&quot;, omit
 * others. &quot;_id&quot; must be specifically removed or it is included by default.
 */
opts = BCON_NEW (&quot;projection&quot;, &quot;{&quot;,
                    &quot;field_name_one&quot;, BCON_BOOL (true),
                    &quot;field_name_two&quot;, BCON_BOOL (true),
                    &quot;_id&quot;, BCON_BOOL (false),
                 &quot;}&quot;,
                 &quot;tailable&quot;, BCON_BOOL (true),
                 &quot;awaitData&quot;, BCON_BOOL (true),
                 &quot;sort&quot;, &quot;{&quot;, &quot;bar&quot;, BCON_INT32 (-1), &quot;}&quot;,
                 &quot;collation&quot;, &quot;{&quot;,
                    &quot;locale&quot;, BCON_UTF8(&quot;en_US&quot;),
                    &quot;caseFirst&quot;, BCON_UTF8 (&quot;lower&quot;),
                 &quot;}&quot;);
read_prefs = mongoc_read_prefs_new (MONGOC_READ_SECONDARY);
cursor =
   mongoc_collection_find_with_opts (collection, filter, opts, read_prefs);
</pre>
<p>The following options are supported.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">BSON type</td> <td style="border-right-style: solid;">Option</td> <td>BSON type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>projection</b></td> <td style="border-right-style: solid;">document</td> <td style="border-right-style: solid;"><b>max</b></td> <td>document</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sort</b></td> <td style="border-right-style: solid;">document</td> <td style="border-right-style: solid;"><b>maxTimeMS</b></td> <td>non-negative int64</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>skip</b></td> <td style="border-right-style: solid;">non-negative int64</td> <td style="border-right-style: solid;"><b>maxAwaitTimeMS</b></td> <td>non-negative int64</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>limit</b></td> <td style="border-right-style: solid;">non-negative int64</td> <td style="border-right-style: solid;"><b>min</b></td> <td>document</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>batchSize</b></td> <td style="border-right-style: solid;">non-negative int64</td> <td style="border-right-style: solid;"><b>noCursorTimeout</b></td> <td>bool</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>exhaust</b></td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;"><b>oplogReplay</b></td> <td>bool</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>hint</b></td> <td style="border-right-style: solid;">string or document</td> <td style="border-right-style: solid;"><b>readConcern</b></td> <td>document</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>allowPartialResults</b></td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;"><b>returnKey</b></td> <td>bool</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>awaitData</b></td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;"><b>sessionId</b></td> <td>(none)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>collation</b></td> <td style="border-right-style: solid;">document</td> <td style="border-right-style: solid;"><b>showRecordId</b></td> <td>bool</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>comment</b></td> <td style="border-right-style: solid;">any</td> <td style="border-right-style: solid;"><b>singleBatch</b></td> <td>bool</td> </tr> <tr> <td style="border-right-style: solid;"><b>allowDiskUse</b></td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;"><b>let</b></td> <td>document</td> </tr>
</table>
<p>All options are documented in the reference page for the &quot;find&quot; command &lt;https://www.mongodb.com/docs/master/reference/command/find/&gt; in the MongoDB server manual, except for &quot;maxAwaitTimeMS&quot;, &quot;sessionId&quot;, and &quot;exhaust&quot;.</p>
<p>&quot;maxAwaitTimeMS&quot; is the maximum amount of time for the server to wait on new documents to satisfy a query, if &quot;tailable&quot; and &quot;awaitData&quot; are both true. If no new documents are found, the tailable cursor receives an empty batch. The &quot;maxAwaitTimeMS&quot; option is ignored for MongoDB older than 3.4.</p>
<p>To add a &quot;sessionId&quot;, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>. Then use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</p>
<p>To add a &quot;readConcern&quot;, construct a mongoc_read_concern_t with mongoc_read_concern_new() and configure it with mongoc_read_concern_set_level(). Then use mongoc_read_concern_append() to add the read concern to <b>opts</b>.</p>
<p>&quot;exhaust&quot; requests the construction of an exhaust cursor.</p>
<p>For some options like &quot;collation&quot;, the driver returns an error if the server version is too old to support the feature. Any fields in <b>opts</b> that are not listed here are passed to the server unmodified.</p>
<p><b>allowDiskUse</b> is only supported in MongoDB 4.4+.</p>
<p><b>comment</b> only supports string values prior to MongoDB 4.4.</p> <h2>DEPRECATED OPTIONS</h2>
<p>The <b>snapshot</b> boolean option is removed in MongoDB 4.0. The <b>maxScan</b> option, a non-negative int64, is deprecated in MongoDB 4.0 and will be removed in a future MongoDB version. The <b>oplogReplay</b> boolean option is deprecated in MongoDB 4.4. All of these options are supported by the C Driver with older MongoDB versions.</p>
<p><b>See also:</b></p> <pre>The &quot;find&quot; command &lt;https://www.mongodb.com/docs/master/reference/command/find/&gt; in the MongoDB Manual. All options listed there are supported by the C Driver.  For MongoDB servers before 3.2, the driver transparently converts the query to a legacy OP_QUERY message.</pre>

<h2>THE EXPLAIN COMMAND</h2>
<p>With MongoDB before 3.2, a query with option <b>$explain: true</b> returns information about the query plan, instead of the query results. Beginning in MongoDB 3.2, there is a separate &quot;explain&quot; command. The driver will not convert &quot;$explain&quot; queries to &quot;explain&quot; commands, you must call the &quot;explain&quot; command explicitly:</p> 
<pre>/* MongoDB 3.2+, &quot;explain&quot; command syntax */
command = BCON_NEW (&quot;explain&quot;, &quot;{&quot;,
                    &quot;find&quot;, BCON_UTF8 (&quot;collection_name&quot;),
                    &quot;filter&quot;, &quot;{&quot;, &quot;foo&quot;, BCON_INT32 (1), &quot;}&quot;,
                    &quot;}&quot;);
mongoc_collection_command_simple (collection, command, NULL, &amp;reply, &amp;error);
</pre>
<p><b>See also:</b></p> <pre>The &quot;explain&quot; command &lt;https://www.mongodb.com/docs/master/reference/command/explain/&gt; in the MongoDB Manual.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
