---
title: "mongoc_gridfs_bucket_t(3)"
name: "mongoc_gridfs_bucket_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_t/"
description: "mongoc_gridfs_bucket_t provides a spec-compliant MongoDB GridFS implementation, superseding mongoc_gridfs_t."
---

<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_bucket_t mongoc_gridfs_bucket_t;</code></pre><h2>DESCRIPTION</h2>
<p><b>mongoc_gridfs_bucket_t</b> provides a spec-compliant MongoDB GridFS implementation, superseding mongoc_gridfs_t. See the GridFS MongoDB documentation &lt;https://www.mongodb.com/docs/manual/core/gridfs/&gt;.</p> <h2>THREAD SAFETY</h2>
<p>mongoc_gridfs_bucket_t is NOT thread-safe and should only be used in the same thread as the owning mongoc_client_t.</p> <h2>LIFECYCLE</h2>
<p>It is an error to free a mongoc_gridfs_bucket_t before freeing all derived instances of mongoc_stream_t. The owning mongoc_client_t must outlive the mongoc_gridfs_bucket_t.</p> <h2>EXAMPLE</h2>
<p>example-gridfs-bucket.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   const char *uri_string = &quot;mongodb://localhost:27017/?appname=new-gridfs-example&quot;;
   mongoc_client_t *client;
   mongoc_database_t *db;
   mongoc_stream_t *file_stream;
   mongoc_gridfs_bucket_t *bucket;
   mongoc_cursor_t *cursor;
   bson_t filter;
   bool res;
   bson_value_t file_id;
   bson_error_t error;
   const bson_t *doc;
   char *str;
   mongoc_init();
   if (argc != 3) {
      fprintf(stderr, &quot;usage: %s SOURCE_FILE_PATH FILE_COPY_PATH\n&quot;, argv[0]);
      return EXIT_FAILURE;
   }
   /* 1. Make a bucket. */
   client = mongoc_client_new(uri_string);
   db = mongoc_client_get_database(client, &quot;test&quot;);
   bucket = mongoc_gridfs_bucket_new(db, NULL, NULL, &amp;error);
   if (!bucket) {
      printf(&quot;Error creating gridfs bucket: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   /* 2. Insert a file.  */
   file_stream = mongoc_stream_file_new_for_path(argv[1], O_RDONLY, 0);
   res = mongoc_gridfs_bucket_upload_from_stream(bucket, &quot;my-file&quot;, file_stream, NULL, &amp;file_id, &amp;error);
   if (!res) {
      printf(&quot;Error uploading file: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   /* 3. Download the file in GridFS to a local file. */
   file_stream = mongoc_stream_file_new_for_path(argv[2], O_CREAT | O_RDWR, 0);
   if (!file_stream) {
      perror(&quot;Error opening file stream&quot;);
      return EXIT_FAILURE;
   }
   res = mongoc_gridfs_bucket_download_to_stream(bucket, &amp;file_id, file_stream, &amp;error);
   if (!res) {
      printf(&quot;Error downloading file to stream: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   /* 4. List what files are available in GridFS. */
   bson_init(&amp;filter);
   cursor = mongoc_gridfs_bucket_find(bucket, &amp;filter, NULL);
   while (mongoc_cursor_next(cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json(doc, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   }
   /* 5. Delete the file that we added. */
   res = mongoc_gridfs_bucket_delete_by_id(bucket, &amp;file_id, &amp;error);
   if (!res) {
      printf(&quot;Error deleting the file: %s\n&quot;, error.message);
      return EXIT_FAILURE;
   }
   /* 6. Cleanup. */
   mongoc_stream_close(file_stream);
   mongoc_stream_destroy(file_stream);
   mongoc_cursor_destroy(cursor);
   bson_destroy(&amp;filter);
   mongoc_gridfs_bucket_destroy(bucket);
   mongoc_database_destroy(db);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p><b>See also:</b></p> <pre>The MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</pre>

<pre>The non spec-compliant mongoc_gridfs_t.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
