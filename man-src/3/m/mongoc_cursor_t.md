---
title: "mongoc_cursor_t(3)"
name: "mongoc_cursor_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_t/"
description: "Client-side cursor abstraction"
---

<p>Client-side cursor abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_cursor_t mongoc_cursor_t;</code></pre><p>mongoc_cursor_t provides access to a MongoDB query cursor. It wraps up the wire protocol negotiation required to initiate a query and retrieve an unknown number of documents.</p><p>Common cursor operations include:</p><ul> <li>Determine which host we've connected to with mongoc_cursor_get_host().</li> <li>Retrieve more records with repeated calls to mongoc_cursor_next().</li> <li>Clone a query to repeat execution at a later point with mongoc_cursor_clone().</li> <li>Test for errors with mongoc_cursor_error().</li>
</ul><p>Cursors are lazy, meaning that no connection is established and no network traffic occurs until the first call to mongoc_cursor_next().</p><h2>THREAD SAFETY</h2>
<p><b>mongoc_cursor_t</b> is <i>NOT</i> thread safe. It may only be used from within the thread in which it was created.</p> <h2>EXAMPLE</h2>
<p>Query MongoDB and iterate results</p> 
<pre>/* gcc example-client.c -o example-client $(pkg-config --cflags --libs
 * libmongoc-1.0) */
/* ./example-client [CONNECTION_STRING [COLLECTION_NAME]] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   mongoc_collection_t *collection;
   mongoc_cursor_t *cursor;
   bson_error_t error;
   const bson_t *doc;
   const char *collection_name = &quot;test&quot;;
   bson_t query;
   char *str;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=client-example&quot;;
   mongoc_uri_t *uri;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   if (argc &gt; 2) {
      collection_name = argv[2];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   bson_init(&amp;query);
   collection = mongoc_client_get_collection(client, &quot;test&quot;, collection_name);
   cursor = mongoc_collection_find_with_opts(collection,
                                             &amp;query,
                                             NULL,  /* additional options */
                                             NULL); /* read prefs, NULL for default */
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json(doc, NULL);
      fprintf(stdout, &quot;%s\n&quot;, str);
      bson_free(str);
   }
   if (mongoc_cursor_error(cursor, &amp;error)) {
      fprintf(stderr, &quot;Cursor Failure: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   bson_destroy(&amp;query);
   mongoc_cursor_destroy(cursor);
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
