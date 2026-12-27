---
title: "mongoc_cursor_error_document(3)"
name: "mongoc_cursor_error_document"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_error_document/"
description: "mongoc_cursor_error_document – This function checks to see if an error has occurred while iterating the cursor."
---

<pre><code>bool
mongoc_cursor_error_document (mongoc_cursor_t *cursor,
                              bson_error_t *error,
                              const bson_t **reply);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li> <li><b>reply</b>: A location for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function checks to see if an error has occurred while iterating the cursor.</p>
<p>If an error occurred client-side, for example if there was a network error or timeout, or the cursor was created with invalid parameters, then <b>reply</b> is set to an empty BSON document. If an error occurred server-side, <b>reply</b> is set to the server's reply document with information about the error.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> and <b>reply</b> parameters.</p> <h2>RETURNS</h2>
<p>False if no error has occurred, otherwise true and <b>error</b> is set.</p>
<p>If the function returns true and <b>reply</b> is not NULL, then <b>reply</b> is set to a pointer to a BSON document, which is either empty or the server's error response. The document is invalid after the cursor is freed with mongoc_cursor_destroy().</p> <h2>EXAMPLE</h2>
<p>This example shows the difference between a client-side and server-side error. If the client cannot connect to the server, for example, the error message includes &quot;No suitable servers found&quot; and <b>reply</b> is set to an empty BSON document.</p>
<p>On the other hand, if the client connects to the server successfully and attempts to execute an invalid query, the error message comes from the server and <b>reply</b> is set to the server's reply document, with fields <b>errmsg</b> and <b>code</b>.</p> 
<pre>void
run_query (const char *uri_str, const bson_t *query)
{
   mongoc_client_t *client;
   mongoc_collection_t *collection;
   mongoc_cursor_t *cursor;
   const bson_t *doc;
   bson_error_t error;
   const bson_t *reply;
   char *str;
   client = mongoc_client_new (uri_str);
   mongoc_client_set_error_api (client, 2);
   collection = mongoc_client_get_collection (client, &quot;db&quot;, &quot;collection&quot;);
   cursor = mongoc_collection_find_with_opts (
      collection,
      query,
      NULL,  /* additional options */
      NULL); /* read prefs, NULL for default */
   /* this loop is never run: mongoc_cursor_next immediately returns false */
   while (mongoc_cursor_next (cursor, &amp;doc)) {
   }
   if (mongoc_cursor_error_document (cursor, &amp;error, &amp;reply)) {
      str = bson_as_relaxed_extended_json (reply, NULL);
      fprintf (stderr, &quot;Cursor Failure: %s\nReply: %s\n&quot;, error.message, str);
      bson_free (str);
   }
   mongoc_cursor_destroy (cursor);
   mongoc_collection_destroy (collection);
   mongoc_client_destroy (client);
}
int
main (int argc, char *argv[])
{
   bson_t *good_query;
   bson_t *bad_query;
   mongoc_init ();
   /* find documents matching the query {&quot;x&quot;: 1} */
   good_query = BCON_NEW (&quot;x&quot;, BCON_INT64 (1));
   /* Cause a network error. This will print an error and empty reply document:
    *
    * Cursor Failure: No suitable servers found (`serverSelectionTryOnce` set):
    *     [Failed to resolve 'fake-domain']
    *
    * Reply: { }
    *
    */
   run_query (&quot;mongodb://fake-domain/?appname=cursor-example&quot;, good_query);
   /* invalid: {&quot;x&quot;: {&quot;$badOperator&quot;: 1}} */
   bad_query = BCON_NEW (&quot;x&quot;, &quot;{&quot;, &quot;$badOperator&quot;, BCON_INT64 (1), &quot;}&quot;);
   /* Cause a server error. This will print an error and server reply document:
    *
    * Cursor Failure: unknown operator: $badOperator
    *
    * Reply:
    * {&quot;ok&quot;: 0.0,
    *  &quot;errmsg&quot;:&quot;unknown operator: $badOperator&quot;,
    *  &quot;code&quot;: 2,
    *  &quot;codeName&quot;:&quot;BadValue&quot;
    * }
    *
    */
   run_query (&quot;mongodb://localhost/?appname=cursor-example&quot;, bad_query);
   bson_destroy (good_query);
   bson_destroy (bad_query);
   mongoc_cleanup ();
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
