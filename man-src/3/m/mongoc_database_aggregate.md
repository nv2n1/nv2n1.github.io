---
title: "mongoc_database_aggregate(3)"
name: "mongoc_database_aggregate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_aggregate/"
description: "mongoc_database_aggregate – This function creates a cursor which sends the aggregate command on the underlying database upon the first call to mongoc_cursor_next()."
---

<pre><code>mongoc_cursor_t *
mongoc_database_aggregate (mongoc_database_t *database,
                           const bson_t *pipeline,
                           const bson_t *opts,
                           const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>pipeline</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;, either a BSON array or a BSON document containing an array field named &quot;pipeline&quot;.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing options for the command, or <b>NULL</b>.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>readConcern</b>: Construct a mongoc_read_concern_t and use mongoc_read_concern_append() to add the read concern to <b>opts</b>. See the example code for mongoc_client_read_command_with_opts(). Read concern requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>database</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>bypassDocumentValidation</b>: Set to <b>true</b> to skip server-side schema validation of the provided BSON documents.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li> <li><b>batchSize</b>: An <b>int32</b> representing number of documents requested to be returned on each call to mongoc_cursor_next()</li> <li><b>let</b>: A BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Only string values are supported prior to MongoDB 4.4.</li> <li><b>hint</b>: A document or string that specifies the index to use to support the query predicate.</li>
</ul><p>For a list of all options, see the MongoDB Manual entry on the aggregate command &lt;https://www.mongodb.com/docs/manual/reference/command/aggregate/&gt;.</p> <h2>DESCRIPTION</h2>
<p>This function creates a cursor which sends the aggregate command on the underlying database upon the first call to mongoc_cursor_next(). For more information on building aggregation pipelines, see the MongoDB Manual entry on the aggregate command &lt;https://www.mongodb.com/docs/manual/reference/command/aggregate/&gt;. Note that the pipeline must start with a compatible stage that does not require an underlying collection (e.g. &quot;$currentOp&quot;, &quot;$listLocalSessions&quot;).</p>
<p>Read preferences, read and write concern, and collation can be overridden by various sources. The highest-priority sources for these options are listed first in the following table. In a transaction, read concern and write concern are prohibited in <b>opts</b> and the read preference must be primary or NULL. Write concern is applied from <b>opts</b>, or if <b>opts</b> has no write concern and the aggregation pipeline includes &quot;$out&quot;, the write concern is applied from <b>database</b>.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Read Preferences</td> <td style="border-right-style: solid;">Read Concern</td> <td style="border-right-style: solid;">Write Concern</td> <td>Collation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>read_prefs</b></td> <td style="border-right-style: solid;"><b>opts</b></td> <td style="border-right-style: solid;"><b>opts</b></td> <td><b>opts</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Transaction</td> <td style="border-right-style: solid;">Transaction</td> <td style="border-right-style: solid;">Transaction</td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>database</b></td> <td style="border-right-style: solid;"><b>database</b></td> <td style="border-right-style: solid;"><b>database</b></td> <td></td> </tr>
</table>
<p>See the example for transactions and for the &quot;distinct&quot; command with opts.</p>
<p>This function is considered a retryable read operation unless the pipeline contains a write stage like $out or $merge. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>RETURNS</h2>
<p>This function returns a newly allocated mongoc_cursor_t that should be freed with mongoc_cursor_destroy() when no longer in use. The returned mongoc_cursor_t is never <b>NULL</b>, even on error. The user must call mongoc_cursor_next() on the returned mongoc_cursor_t to execute the initial command.</p>
<p>Cursor errors can be checked with mongoc_cursor_error_document(). It always fills out the <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; if an error occurred, and optionally includes a server reply document if the error occurred server-side.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;mongoc/mongoc.h&gt;
static mongoc_cursor_t *
current_op_query (mongoc_client_t *client)
{
   mongoc_cursor_t *cursor;
   mongoc_database_t *database;
   bson_t *pipeline;
   pipeline = BCON_NEW (&quot;pipeline&quot;,
                        &quot;[&quot;,
                        &quot;{&quot;,
                        &quot;$currentOp&quot;,
                        &quot;{&quot;,
                        &quot;}&quot;,
                        &quot;}&quot;,
                        &quot;]&quot;);
   /* $currentOp must be run on the admin database */
   database = mongoc_client_get_database (client, &quot;admin&quot;);
   cursor = mongoc_database_aggregate (
      database, pipeline, NULL, NULL);
   bson_destroy (pipeline);
   mongoc_database_destroy (database);
   return cursor;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
