---
title: "mongoc_client_pool_t(3)"
name: "mongoc_client_pool_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_t/"
description: "mongoc_client_pool_t is the basis for multi-threading in the MongoDB C driver."
---

<p>A connection pool for multi-threaded programs. See Connection Pooling &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/connect/connection-pools/.&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct _mongoc_client_pool_t mongoc_client_pool_t</code></pre><p>mongoc_client_pool_t is the basis for multi-threading in the MongoDB C driver. Since mongoc_client_t structures are not thread-safe, this structure is used to retrieve a new mongoc_client_t for a given thread. This structure is thread-safe, except for its destructor method, mongoc_client_pool_destroy(), which is not thread-safe and must only be called from one thread.</p><h2>EXAMPLE</h2>
<p>example-pool.c</p> 
<pre>/* gcc example-pool.c -o example-pool $(pkg-config --cflags --libs
 * libmongoc-1.0) */
/* ./example-pool [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
static pthread_mutex_t mutex;
static bool in_shutdown = false;
static void *
worker(void *data)
{
   mongoc_client_pool_t *pool = data;
   mongoc_client_t *client;
   bson_t ping = BSON_INITIALIZER;
   bson_error_t error;
   bool r;
   BSON_APPEND_INT32(&amp;ping, &quot;ping&quot;, 1);
   while (true) {
      client = mongoc_client_pool_pop(pool);
      /* Do something with client. If you are writing an HTTP server, you
       * probably only want to hold onto the client for the portion of the
       * request performing database queries.
       */
      r = mongoc_client_command_simple(client, &quot;admin&quot;, &amp;ping, NULL, NULL, &amp;error);
      if (!r) {
         fprintf(stderr, &quot;%s\n&quot;, error.message);
      }
      mongoc_client_pool_push(pool, client);
      pthread_mutex_lock(&amp;mutex);
      if (in_shutdown || !r) {
         pthread_mutex_unlock(&amp;mutex);
         break;
      }
      pthread_mutex_unlock(&amp;mutex);
   }
   bson_destroy(&amp;ping);
   return NULL;
}
int
main(int argc, char *argv[])
{
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=pool-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   mongoc_client_pool_t *pool;
   pthread_t threads[10];
   unsigned i;
   void *ret;
   pthread_mutex_init(&amp;mutex, NULL);
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   pool = mongoc_client_pool_new(uri);
   mongoc_client_pool_set_error_api(pool, 2);
   for (i = 0; i &lt; 10; i++) {
      pthread_create(&amp;threads[i], NULL, worker, pool);
   }
   sleep(10);
   pthread_mutex_lock(&amp;mutex);
   in_shutdown = true;
   pthread_mutex_unlock(&amp;mutex);
   for (i = 0; i &lt; 10; i++) {
      pthread_join(threads[i], &amp;ret);
   }
   mongoc_client_pool_destroy(pool);
   mongoc_uri_destroy(uri);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
