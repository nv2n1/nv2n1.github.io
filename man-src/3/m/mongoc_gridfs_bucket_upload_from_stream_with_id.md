---
title: "mongoc_gridfs_bucket_upload_from_stream_with_id(3)"
name: "mongoc_gridfs_bucket_upload_from_stream_with_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_upload_from_stream_with_id/"
description: "mongoc_gridfs_bucket_upload_from_stream_with_id – Reads from the source stream and writes to a new file in GridFS."
---

<pre><code>bool
mongoc_gridfs_bucket_upload_from_stream_with_id (mongoc_gridfs_bucket_t *bucket,
                                                 const bson_value_t *file_id,
                                                 const char *filename,
                                                 mongoc_stream_t *source,
                                                 const bson_t *opts,
                                                 bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bucket</b>: A mongoc_gridfs_bucket_t.</li> <li><b>file_id</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the id of the created file.</li> <li><b>filename</b>: The name of the file to create.</li> <li><b>source</b>: A mongoc_stream_t used as the source of the data to upload.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; or <b>NULL</b>.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive any error or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>chunkSizeBytes</b>: An <b>int32</b> chunk size to use for this file. Overrides the <b>chunkSizeBytes</b> set on <b>bucket</b>.</li> <li><b>metadata</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; representing metadata to include with the file.</li>
</ul><h2>DESCRIPTION</h2>
<p>Reads from the <b>source</b> stream and writes to a new file in GridFS. To have libmongoc generate an id, use mongoc_gridfs_bucket_upload_from_stream().</p>
<p>Reads from the <b>source</b> stream using mongoc_stream_read() until the return value indicates end-of-file. The <b>source</b> stream is not closed after calling mongoc_gridfs_bucket_upload_from_stream(); call mongoc_stream_close() after.</p> <h2>RETURNS</h2>
<p>True if the operation succeeded. False otherwise and sets <b>error</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_file_new() and mongoc_stream_file_new_for_path(), which can be used to create a source stream from a file.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
