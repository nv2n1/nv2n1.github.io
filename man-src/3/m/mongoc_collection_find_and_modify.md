---
title: "mongoc_collection_find_and_modify(3)"
name: "mongoc_collection_find_and_modify"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_find_and_modify/"
description: "mongoc_collection_find_and_modify – Update and return an object."
---

<pre><code>bool
mongoc_collection_find_and_modify (mongoc_collection_t *collection,
                                   const bson_t *query,
                                   const bson_t *sort,
                                   const bson_t *update,
                                   const bson_t *fields,
                                   bool _remove,
                                   bool upsert,
                                   bool _new,
                                   bson_t *reply,
                                   bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>query</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to locate target document(s).</li> <li><b>sort</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the sort order for <b>query</b>.</li> <li><b>update</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing an update spec.</li> <li><b>fields</b>: An optional <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the fields to return or <b>NULL</b>.</li> <li><b>_remove</b>: If the matching documents should be removed.</li> <li><b>upsert</b>: If an upsert should be performed.</li> <li><b>_new</b>: If the new version of the document should be returned.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Update and return an object.</p>
<p>This is a thin wrapper around the <b>findAndModify</b> command. Either <b>update</b> or <b>_remove</b> arguments are required.</p>
<p>As of MongoDB 3.2, the mongoc_write_concern_t specified on the mongoc_collection_t will be used, if any.</p>
<p><b>reply</b> is always initialized, and must be freed with <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p>
<p>On success, the output <b>reply</b> contains the full server reply to the <b>findAndModify</b> command. See the MongoDB Manual page for findAndModify &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/#output&gt; for the expected server reply.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>If given invalid arguments or a server/network error occurs, returns <b>false</b> and sets <b>error</b>. Otherwise, succeeds and returns <b>true</b>. A write concern timeout or write concern error is considered a failure.</p>
<p><b>See also:</b></p> <pre>mongoc_collection_find_and_modify_with_opts().</pre>

<h2>EXAMPLE</h2>
<p>find-and-modify.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
int
main(void)
{
   mongoc_collection_t *collection;
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://127.0.0.1:27017/?appname=find-and-modify-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   bson_t *query;
   bson_t *update;
   bson_t reply;
   char *str;
   mongoc_init();
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   collection = mongoc_client_get_collection(client, &quot;test&quot;, &quot;test&quot;);
   /*
    * Build our query, {&quot;cmpxchg&quot;: 1}
    */
   query = BCON_NEW(&quot;cmpxchg&quot;, BCON_INT32(1));
   /*
    * Build our update. {&quot;$set&quot;: {&quot;cmpxchg&quot;: 2}}
    */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;cmpxchg&quot;, BCON_INT32(2), &quot;}&quot;);
   /*
    * Submit the findAndModify.
    */
   if (!mongoc_collection_find_and_modify(collection, query, NULL, update, NULL, false, false, true, &amp;reply, &amp;error)) {
      fprintf(stderr, &quot;find_and_modify() failure: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   /*
    * Print the result as JSON.
    */
   str = bson_as_canonical_extended_json(&amp;reply, NULL);
   printf(&quot;%s\n&quot;, str);
   bson_free(str);
   /*
    * Cleanup.
    */
   bson_destroy(query);
   bson_destroy(update);
   bson_destroy(&amp;reply);
   mongoc_collection_destroy(collection);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
