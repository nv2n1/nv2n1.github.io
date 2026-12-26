---
title: "mongoc_client_t(3)"
name: "mongoc_client_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_t/"
description: "mongoc_client_t is an opaque type that provides access to a MongoDB server, replica set, or sharded cluster."
---

<p>A single-threaded MongoDB connection. See Connection Pooling &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/connect/connection-pools/.&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_client_t mongoc_client_t;
typedef mongoc_stream_t *(*mongoc_stream_initiator_t) (
   const mongoc_uri_t *uri,
   const mongoc_host_list_t *host,
   void *user_data,
   bson_error_t *error);</code></pre><p>mongoc_client_t is an opaque type that provides access to a MongoDB server, replica set, or sharded cluster. It maintains management of underlying sockets and routing to individual nodes based on mongoc_read_prefs_t or mongoc_write_concern_t.</p><h2>STREAMS</h2>
<p>The underlying transport for a given client can be customized, wrapped or replaced by any implementation that fulfills mongoc_stream_t. A custom transport can be set with mongoc_client_set_stream_initiator().</p> <h2>THREAD SAFETY</h2>
<p><b>mongoc_client_t</b> is <i>NOT</i> thread-safe and should only be used from one thread at a time. When used in multi-threaded scenarios, it is recommended that you use the thread-safe mongoc_client_pool_t to retrieve a <b>mongoc_client_t</b> for your thread.</p> <h2>FORK SAFETY</h2>
<p>A mongoc_client_t is only usable in the parent process after a fork. The child process must call mongoc_client_reset().</p> <h2>EXAMPLE</h2>
<p>example-client.c</p> 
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
