---
title: "mongoc_database_find_collections_with_opts(3)"
name: "mongoc_database_find_collections_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_find_collections_with_opts/"
description: "mongoc_database_find_collections_with_opts – Fetches a cursor containing documents, each corresponding to a collection on this database."
---

<pre><code>mongoc_cursor_t *
mongoc_database_find_collections_with_opts (mongoc_database_t *database,
                                            const bson_t *opts);</code></pre><p>Fetches a cursor containing documents, each corresponding to a collection on this database.</p><p>To get collection names only, use mongoc_database_get_collection_names_with_opts().</p><p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If retryreads is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing additional options.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>database</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><p>For a list of all options, see the MongoDB Manual entry on the listCollections command &lt;https://www.mongodb.com/docs/manual/reference/command/listCollections/&gt;.</p> <h2>ERRORS</h2>
<p>Use mongoc_cursor_error() on the returned cursor to check for errors.</p> <h2>RETURNS</h2>
<p>This function returns a newly allocated mongoc_cursor_t that should be freed with mongoc_cursor_destroy() when no longer in use. The returned mongoc_cursor_t is never <b>NULL</b>, even on error. The user must call mongoc_cursor_next() on the returned mongoc_cursor_t to execute the initial command.</p>
<p>Cursor errors can be checked with mongoc_cursor_error_document(). It always fills out the <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; if an error occurred, and optionally includes a server reply document if the error occurred server-side.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><p>In the returned cursor each result corresponds to the server's representation of a collection in this database.</p>
<p>The cursor functions mongoc_cursor_set_limit(), mongoc_cursor_set_batch_size(), and mongoc_cursor_set_max_await_time_ms() have no use on the returned cursor.</p> <h2>EXAMPLES</h2> 
<pre>{
   bson_t opts = BSON_INITIALIZER;
   bson_t name_filter;
   const bson_t *doc;
   bson_iter_t iter;
   bson_error_t error;
   mongoc_cursor_t *cursor;
   BSON_APPEND_DOCUMENT_BEGIN (&amp;opts, &quot;filter&quot;, &amp;name_filter);
   /* find collections with names like &quot;abbbbc&quot; */
   BSON_APPEND_REGEX (&amp;name_filter, &quot;name&quot;, &quot;ab+c&quot;, NULL);
   bson_append_document_end (&amp;opts, &amp;name_filter);
   cursor = mongoc_database_find_collections_with_opts (database, &amp;opts);
   while (mongoc_cursor_next (cursor, &amp;doc)) {
      bson_iter_init_find (&amp;iter, doc, &quot;name&quot;);
      printf (&quot;found collection: %s\n&quot;, bson_iter_utf8 (&amp;iter, NULL));
   }
   if (mongoc_cursor_error (cursor, &amp;error)) {
      fprintf (stderr, &quot;%s\n&quot;, error.message);
   }
   mongoc_cursor_destroy (cursor);
   bson_destroy (&amp;opts);
}
</pre>
<p><b>See also:</b></p> <pre>mongoc_database_get_collection_names_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
