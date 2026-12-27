---
title: "mongoc_change_stream_t(3)"
name: "mongoc_change_stream_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_change_stream_t/"
description: "mongoc_change_stream_t is a handle to a change stream."
---

<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_change_stream_t mongoc_change_stream_t;</code></pre><p>mongoc_change_stream_t is a handle to a change stream. A collection change stream can be obtained using mongoc_collection_watch().</p><p>It is recommended to use a mongoc_change_stream_t and its functions instead of a raw aggregation with a $changeStream stage. For more information see the MongoDB Manual Entry on Change Streams &lt;https://www.mongodb.com/docs/manual/changeStreams&gt;.</p><h2>EXAMPLE</h2>
<p>example-collection-watch.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
int
main(void)
{
   bson_t empty = BSON_INITIALIZER;
   const bson_t *doc;
   bson_t *to_insert = BCON_NEW(&quot;x&quot;, BCON_INT32(1));
   const bson_t *err_doc;
   bson_error_t error;
   const char *uri_string;
   mongoc_uri_t *uri;
   mongoc_client_t *client;
   mongoc_collection_t *coll;
   mongoc_change_stream_t *stream;
   mongoc_write_concern_t *wc = mongoc_write_concern_new();
   bson_t opts = BSON_INITIALIZER;
   bool r;
   mongoc_init();
   uri_string = &quot;mongodb://&quot;
                &quot;localhost:27017,localhost:27018,localhost:&quot;
                &quot;27019/db?replicaSet=rs0&quot;;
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
   coll = mongoc_client_get_collection(client, &quot;db&quot;, &quot;coll&quot;);
   stream = mongoc_collection_watch(coll, &amp;empty, NULL);
   mongoc_write_concern_set_wmajority(wc, 10000);
   mongoc_write_concern_append(wc, &amp;opts);
   r = mongoc_collection_insert_one(coll, to_insert, &amp;opts, NULL, &amp;error);
   if (!r) {
      fprintf(stderr, &quot;Error: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json = bson_as_relaxed_extended_json(doc, NULL);
      fprintf(stderr, &quot;Got document: %s\n&quot;, as_json);
      bson_free(as_json);
   }
   if (mongoc_change_stream_error_document(stream, &amp;error, &amp;err_doc)) {
      if (!bson_empty(err_doc)) {
         fprintf(stderr, &quot;Server Error: %s\n&quot;, bson_as_relaxed_extended_json(err_doc, NULL));
      } else {
         fprintf(stderr, &quot;Client Error: %s\n&quot;, error.message);
      }
      return EXIT_FAILURE;
   }
   bson_destroy(to_insert);
   mongoc_write_concern_destroy(wc);
   bson_destroy(&amp;opts);
   mongoc_change_stream_destroy(stream);
   mongoc_collection_destroy(coll);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h3>Starting and Resuming</h3>
<p>All <b>watch</b> functions accept several options to indicate where a change stream should start returning changes from: <b>resumeAfter</b>, <b>startAfter</b>, and <b>startAtOperationTime</b>.</p>
<p>All changes returned by mongoc_change_stream_next() include a resume token in the <b>_id</b> field. MongoDB 4.2 also includes an additional resume token in each &quot;aggregate&quot; and &quot;getMore&quot; command response, which points to the end of that response's batch. The current token is automatically cached by libmongoc. In the event of an error, libmongoc attempts to recreate the change stream starting where it left off by passing the cached resume token. libmongoc only attempts to resume once, but client applications can access the cached resume token with mongoc_change_stream_get_resume_token() and use it for their own resume logic by passing it as either the <b>resumeAfter</b> or <b>startAfter</b> option.</p>
<p>Additionally, change streams can start returning changes at an operation time by using the <b>startAtOperationTime</b> field. This can be the timestamp returned in the <b>operationTime</b> field of a command reply.</p>
<p><b>resumeAfter</b>, <b>startAfter</b>, and <b>startAtOperationTime</b> are mutually exclusive options. Setting more than one will result in a server error.</p>
<p>The following example implements custom resuming logic, persisting the resume token in a file.</p>
<p>example-resume.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
/* An example implementation of custom resume logic in a change stream.
 * example-resume starts a client-wide change stream and persists the resume
 * token in a file &quot;resume-token.json&quot;. On restart, if &quot;resume-token.json&quot;
 * exists, the change stream starts watching after the persisted resume token.
 *
 * This behavior allows a user to exit example-resume, and restart it later
 * without missing any change events.
 */
#include &lt;unistd.h&gt;
static const char *RESUME_TOKEN_PATH = &quot;resume-token.json&quot;;
static bool
_save_resume_token(const bson_t *doc)
{
   FILE *file_stream;
   bson_iter_t iter;
   bson_t resume_token_doc;
   char *as_json = NULL;
   size_t as_json_len;
   const bson_value_t *resume_token;
   if (!bson_iter_init_find(&amp;iter, doc, &quot;_id&quot;)) {
      fprintf(stderr, &quot;reply does not contain operationTime.&quot;);
      return false;
   }
   resume_token = bson_iter_value(&amp;iter);
   /* store the resume token in a document, { resumeAfter: &lt;resume token&gt; }
    * which we can later append easily. */
   file_stream = fopen(RESUME_TOKEN_PATH, &quot;w+&quot;);
   if (!file_stream) {
      fprintf(stderr, &quot;failed to open %s for writing\n&quot;, RESUME_TOKEN_PATH);
      return false;
   }
   bson_init(&amp;resume_token_doc);
   BSON_APPEND_VALUE(&amp;resume_token_doc, &quot;resumeAfter&quot;, resume_token);
   as_json = bson_as_canonical_extended_json(&amp;resume_token_doc, &amp;as_json_len);
   bson_destroy(&amp;resume_token_doc);
   size_t n_written = 0;
   while (n_written &lt; as_json_len) {
      ssize_t r = fwrite((void *)(as_json + n_written), sizeof(char), as_json_len - n_written, file_stream);
      if (r == -1) {
         fprintf(stderr, &quot;failed to write to %s\n&quot;, RESUME_TOKEN_PATH);
         bson_free(as_json);
         fclose(file_stream);
         return false;
      }
      n_written += r;
   }
   bson_free(as_json);
   fclose(file_stream);
   return true;
}
bool
_load_resume_token(bson_t *opts)
{
   bson_error_t error;
   bson_json_reader_t *reader;
   bson_t doc;
   /* if the file does not exist, skip. */
   if (-1 == access(RESUME_TOKEN_PATH, R_OK)) {
      return true;
   }
   reader = bson_json_reader_new_from_file(RESUME_TOKEN_PATH, &amp;error);
   if (!reader) {
      fprintf(stderr, &quot;failed to open %s for reading: %s\n&quot;, RESUME_TOKEN_PATH, error.message);
      return false;
   }
   bson_init(&amp;doc);
   if (-1 == bson_json_reader_read(reader, &amp;doc, &amp;error)) {
      fprintf(stderr, &quot;failed to read doc from %s\n&quot;, RESUME_TOKEN_PATH);
      bson_destroy(&amp;doc);
      bson_json_reader_destroy(reader);
      return false;
   }
   printf(&quot;found cached resume token in %s, resuming change stream.\n&quot;, RESUME_TOKEN_PATH);
   bson_concat(opts, &amp;doc);
   bson_destroy(&amp;doc);
   bson_json_reader_destroy(reader);
   return true;
}
int
main(void)
{
   int exit_code = EXIT_FAILURE;
   const char *uri_string;
   mongoc_uri_t *uri = NULL;
   bson_error_t error;
   mongoc_client_t *client = NULL;
   bson_t pipeline = BSON_INITIALIZER;
   bson_t opts = BSON_INITIALIZER;
   mongoc_change_stream_t *stream = NULL;
   const bson_t *doc;
   const int max_time = 30; /* max amount of time, in seconds, that
                               mongoc_change_stream_next can block. */
   mongoc_init();
   uri_string = &quot;mongodb://localhost:27017/db?replicaSet=rs0&quot;;
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto cleanup;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto cleanup;
   }
   if (!_load_resume_token(&amp;opts)) {
      goto cleanup;
   }
   BSON_APPEND_INT64(&amp;opts, &quot;maxAwaitTimeMS&quot;, max_time * 1000);
   printf(&quot;listening for changes on the client (max %d seconds).\n&quot;, max_time);
   stream = mongoc_client_watch(client, &amp;pipeline, &amp;opts);
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json;
      as_json = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;change received: %s\n&quot;, as_json);
      bson_free(as_json);
      if (!_save_resume_token(doc)) {
         goto cleanup;
      }
   }
   exit_code = EXIT_SUCCESS;
cleanup:
   mongoc_uri_destroy(uri);
   bson_destroy(&amp;pipeline);
   bson_destroy(&amp;opts);
   mongoc_change_stream_destroy(stream);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return exit_code;
}
</pre>
<p>The following example shows using <b>startAtOperationTime</b> to synchronize a change stream with another operation.</p>
<p>example-start-at-optime.c</p> 
<pre>/* An example of starting a change stream with startAtOperationTime. */
#include &lt;mongoc/mongoc.h&gt;
int
main(void)
{
   int exit_code = EXIT_FAILURE;
   const char *uri_string;
   mongoc_uri_t *uri = NULL;
   bson_error_t error;
   mongoc_client_t *client = NULL;
   mongoc_collection_t *coll = NULL;
   bson_t pipeline = BSON_INITIALIZER;
   bson_t opts = BSON_INITIALIZER;
   mongoc_change_stream_t *stream = NULL;
   bson_iter_t iter;
   const bson_t *doc;
   bson_value_t cached_operation_time = {0};
   int i;
   bool r;
   mongoc_init();
   uri_string = &quot;mongodb://localhost:27017/db?replicaSet=rs0&quot;;
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      goto cleanup;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      goto cleanup;
   }
   /* insert five documents. */
   coll = mongoc_client_get_collection(client, &quot;db&quot;, &quot;coll&quot;);
   for (i = 0; i &lt; 5; i++) {
      bson_t reply;
      bson_t *insert_cmd = BCON_NEW(&quot;insert&quot;, &quot;coll&quot;, &quot;documents&quot;, &quot;[&quot;, &quot;{&quot;, &quot;x&quot;, BCON_INT64(i), &quot;}&quot;, &quot;]&quot;);
      r = mongoc_collection_write_command_with_opts(coll, insert_cmd, NULL, &amp;reply, &amp;error);
      bson_destroy(insert_cmd);
      if (!r) {
         bson_destroy(&amp;reply);
         fprintf(stderr, &quot;failed to insert: %s\n&quot;, error.message);
         goto cleanup;
      }
      if (i == 0) {
         /* cache the operation time in the first reply. */
         if (bson_iter_init_find(&amp;iter, &amp;reply, &quot;operationTime&quot;)) {
            bson_value_copy(bson_iter_value(&amp;iter), &amp;cached_operation_time);
         } else {
            fprintf(stderr, &quot;reply does not contain operationTime.&quot;);
            bson_destroy(&amp;reply);
            goto cleanup;
         }
      }
      bson_destroy(&amp;reply);
   }
   /* start a change stream at the first returned operationTime. */
   BSON_APPEND_VALUE(&amp;opts, &quot;startAtOperationTime&quot;, &amp;cached_operation_time);
   stream = mongoc_collection_watch(coll, &amp;pipeline, &amp;opts);
   /* since the change stream started at the operation time of the first
    * insert, the five inserts are returned. */
   printf(&quot;listening for changes on db.coll:\n&quot;);
   while (mongoc_change_stream_next(stream, &amp;doc)) {
      char *as_json;
      as_json = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;change received: %s\n&quot;, as_json);
      bson_free(as_json);
   }
   exit_code = EXIT_SUCCESS;
cleanup:
   mongoc_uri_destroy(uri);
   bson_destroy(&amp;pipeline);
   bson_destroy(&amp;opts);
   if (cached_operation_time.value_type) {
      bson_value_destroy(&amp;cached_operation_time);
   }
   mongoc_change_stream_destroy(stream);
   mongoc_collection_destroy(coll);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return exit_code;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
