---
title: "mongoc_gridfs_t(3)"
name: "mongoc_gridfs_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_t/"
description: "mongoc_gridfs_t provides a MongoDB gridfs implementation."
---

<p><b>Warning:</b></p> <p>This GridFS implementation does not conform to the MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;. For a spec compliant implementation, use mongoc_gridfs_bucket_t.</p><h2>SYNOPSIS</h2>
<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_t mongoc_gridfs_t;</code></pre><h2>DESCRIPTION</h2>
<p><b>mongoc_gridfs_t</b> provides a MongoDB gridfs implementation. The system as a whole is made up of <b>gridfs</b> objects, which contain <b>gridfs_files</b> and <b>gridfs_file_lists</b>. Essentially, a basic file system API.</p>
<p>There are extensive caveats about the kind of use cases gridfs is practical for. In particular, any writing after initial file creation is likely to both break any concurrent readers and be quite expensive. That said, this implementation does allow for arbitrary writes to existing gridfs object, just use them with caution.</p>
<p>mongoc_gridfs also integrates tightly with the mongoc_stream_t abstraction, which provides some convenient wrapping for file creation and reading/writing. It can be used without, but its worth looking to see if your problem can fit that model.</p>
<p><b>Warning:</b></p> <p><b>mongoc_gridfs_t</b> does not support read preferences. In a replica set, GridFS queries are always routed to the primary.</p><h2>THREAD SAFETY</h2>
<p><b>mongoc_gridfs_t</b> is NOT thread-safe and should only be used in the same thread as the owning mongoc_client_t.</p> <h2>LIFECYCLE</h2>
<p>It is an error to free a <b>mongoc_gridfs_t</b> before freeing all related instances of mongoc_gridfs_file_t and mongoc_gridfs_file_list_t.</p> <h2>EXAMPLE</h2>
<p>example-gridfs.c</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;assert.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_gridfs_t *gridfs;
   mongoc_gridfs_file_t *file;
   mongoc_gridfs_file_list_t *list;
   mongoc_gridfs_file_opt_t opt = {0};
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://127.0.0.1:27017/?appname=gridfs-example&quot;;
   mongoc_uri_t *uri;
   mongoc_stream_t *stream;
   bson_t filter;
   bson_t opts;
   bson_t child;
   bson_error_t error;
   ssize_t r;
   char buf[4096];
   mongoc_iovec_t iov;
   const char *filename;
   const char *command;
   bson_value_t id;
   if (argc &lt; 2) {
      fprintf(stderr, &quot;usage - %s command ...\n&quot;, argv[0]);
      return EXIT_FAILURE;
   }
   mongoc_init();
   iov.iov_base = (void *)buf;
   iov.iov_len = sizeof buf;
   /* connect to localhost client */
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   assert(client);
   mongoc_client_set_error_api(client, 2);
   /* grab a gridfs handle in test prefixed by fs */
   gridfs = mongoc_client_get_gridfs(client, &quot;test&quot;, &quot;fs&quot;, &amp;error);
   assert(gridfs);
   command = argv[1];
   filename = argv[2];
   if (strcmp(command, &quot;read&quot;) == 0) {
      if (argc != 3) {
         fprintf(stderr, &quot;usage - %s read filename\n&quot;, argv[0]);
         return EXIT_FAILURE;
      }
      file = mongoc_gridfs_find_one_by_filename(gridfs, filename, &amp;error);
      assert(file);
      stream = mongoc_stream_gridfs_new(file);
      assert(stream);
      for (;;) {
         r = mongoc_stream_readv(stream, &amp;iov, 1, -1, 0);
         assert(r &gt;= 0);
         if (r == 0) {
            break;
         }
         if (fwrite(iov.iov_base, 1, r, stdout) != (size_t)r) {
            fprintf(stderr, &quot;Failed to write to stdout. Exiting.\n&quot;);
            exit(1);
         }
      }
      mongoc_stream_destroy(stream);
      mongoc_gridfs_file_destroy(file);
   } else if (strcmp(command, &quot;list&quot;) == 0) {
      bson_init(&amp;filter);
      bson_init(&amp;opts);
      bson_append_document_begin(&amp;opts, &quot;sort&quot;, -1, &amp;child);
      BSON_APPEND_INT32(&amp;child, &quot;filename&quot;, 1);
      bson_append_document_end(&amp;opts, &amp;child);
      list = mongoc_gridfs_find_with_opts(gridfs, &amp;filter, &amp;opts);
      bson_destroy(&amp;filter);
      bson_destroy(&amp;opts);
      while ((file = mongoc_gridfs_file_list_next(list))) {
         const char *name = mongoc_gridfs_file_get_filename(file);
         printf(&quot;%s\n&quot;, name ? name : &quot;?&quot;);
         mongoc_gridfs_file_destroy(file);
      }
      mongoc_gridfs_file_list_destroy(list);
   } else if (strcmp(command, &quot;write&quot;) == 0) {
      if (argc != 4) {
         fprintf(stderr, &quot;usage - %s write filename input_file\n&quot;, argv[0]);
         return EXIT_FAILURE;
      }
      stream = mongoc_stream_file_new_for_path(argv[3], O_RDONLY, 0);
      assert(stream);
      opt.filename = filename;
      /* the driver generates a file_id for you */
      file = mongoc_gridfs_create_file_from_stream(gridfs, stream, &amp;opt);
      assert(file);
      id.value_type = BSON_TYPE_INT32;
      id.value.v_int32 = 1;
      /* optional: the following method specifies a file_id of any
         BSON type */
      if (!mongoc_gridfs_file_set_id(file, &amp;id, &amp;error)) {
         fprintf(stderr, &quot;%s\n&quot;, error.message);
         return EXIT_FAILURE;
      }
      if (!mongoc_gridfs_file_save(file)) {
         mongoc_gridfs_file_error(file, &amp;error);
         fprintf(stderr, &quot;Could not save: %s\n&quot;, error.message);
         return EXIT_FAILURE;
      }
      mongoc_gridfs_file_destroy(file);
   } else {
      fprintf(stderr, &quot;Unknown command&quot;);
      return EXIT_FAILURE;
   }
   mongoc_gridfs_destroy(gridfs);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p><b>See also:</b></p> <pre>The MongoDB GridFS specification &lt;https://github.com/mongodb/specifications/blob/master/source/gridfs/gridfs-spec.md&gt;.</pre>

<pre>The spec-compliant mongoc_gridfs_bucket_t.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
