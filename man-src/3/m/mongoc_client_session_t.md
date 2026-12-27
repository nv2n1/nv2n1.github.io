---
title: "mongoc_client_session_t(3)"
name: "mongoc_client_session_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_t/"
description: "Use a session for a sequence of operations, optionally with causal consistency. See the MongoDB Manual Entry for Causal Consistency <https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency>."
---

<p>Use a session for a sequence of operations, optionally with causal consistency. See the MongoDB Manual Entry for Causal Consistency &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;.</p> <h2>SYNOPSIS</h2>
<p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p><p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p><p>Unacknowledged writes are prohibited with sessions.</p><p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p><h2>FORK SAFETY</h2>
<p>A mongoc_client_session_t is only usable in the parent process after a fork. The child process must call mongoc_client_reset() on the <b>client</b> field.</p> <h2>EXAMPLE</h2>
<p>example-session.c</p> 
<pre>/* gcc example-session.c -o example-session \
 *     $(pkg-config --cflags --libs libmongoc-1.0) */
/* ./example-session [CONNECTION_STRING] */
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
int
main(int argc, char *argv[])
{
   int exit_code = EXIT_FAILURE;
   mongoc_client_t *client = NULL;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=session-example&quot;;
   mongoc_uri_t *uri = NULL;
   mongoc_client_session_t *client_session = NULL;
   mongoc_collection_t *collection = NULL;
   bson_error_t error;
   bson_t *selector = NULL;
   bson_t *update = NULL;
   bson_t *update_opts = NULL;
   bson_t *find_opts = NULL;
   mongoc_read_prefs_t *secondary = NULL;
   mongoc_cursor_t *cursor = NULL;
   const bson_t *doc;
   char *str;
   bool r;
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
      goto done;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto done;
   }
   mongoc_client_set_error_api(client, 2);
   /* pass NULL for options - by default the session is causally consistent */
   client_session = mongoc_client_start_session(client, NULL, &amp;error);
   if (!client_session) {
      fprintf(stderr, &quot;Failed to start session: %s\n&quot;, error.message);
      goto done;
   }
   collection = mongoc_client_get_collection(client, &quot;test&quot;, &quot;collection&quot;);
   selector = BCON_NEW(&quot;_id&quot;, BCON_INT32(1));
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;x&quot;, BCON_INT32(1), &quot;}&quot;);
   update_opts = bson_new();
   if (!mongoc_client_session_append(client_session, update_opts, &amp;error)) {
      fprintf(stderr, &quot;Could not add session to opts: %s\n&quot;, error.message);
      goto done;
   }
   r = mongoc_collection_update_one(collection, selector, update, update_opts, NULL /* reply */, &amp;error);
   if (!r) {
      fprintf(stderr, &quot;Update failed: %s\n&quot;, error.message);
      goto done;
   }
   bson_destroy(selector);
   selector = BCON_NEW(&quot;_id&quot;, BCON_INT32(1));
   secondary = mongoc_read_prefs_new(MONGOC_READ_SECONDARY);
   find_opts = BCON_NEW(&quot;maxTimeMS&quot;, BCON_INT32(2000));
   if (!mongoc_client_session_append(client_session, find_opts, &amp;error)) {
      fprintf(stderr, &quot;Could not add session to opts: %s\n&quot;, error.message);
      goto done;
   }
   /* read from secondary. since we're in a causally consistent session, the
    * data is guaranteed to reflect the update we did on the primary. the query
    * blocks waiting for the secondary to catch up, if necessary, or times out
    * and fails after 2000 ms.
    */
   cursor = mongoc_collection_find_with_opts(collection, selector, find_opts, secondary);
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_relaxed_extended_json(doc, NULL);
      fprintf(stdout, &quot;%s\n&quot;, str);
      bson_free(str);
   }
   if (mongoc_cursor_error(cursor, &amp;error)) {
      fprintf(stderr, &quot;Cursor Failure: %s\n&quot;, error.message);
      goto done;
   }
   exit_code = EXIT_SUCCESS;
done:
   if (find_opts) {
      bson_destroy(find_opts);
   }
   if (update) {
      bson_destroy(update);
   }
   if (selector) {
      bson_destroy(selector);
   }
   if (update_opts) {
      bson_destroy(update_opts);
   }
   if (secondary) {
      mongoc_read_prefs_destroy(secondary);
   }
   /* destroy cursor, collection, session before the client they came from */
   if (cursor) {
      mongoc_cursor_destroy(cursor);
   }
   if (collection) {
      mongoc_collection_destroy(collection);
   }
   if (client_session) {
      mongoc_client_session_destroy(client_session);
   }
   if (uri) {
      mongoc_uri_destroy(uri);
   }
   if (client) {
      mongoc_client_destroy(client);
   }
   mongoc_cleanup();
   return exit_code;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
