---
title: "mongoc_gridfs_bucket_open_upload_stream_with_id(3)"
name: "mongoc_gridfs_bucket_open_upload_stream_with_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_open_upload_stream_with_id/"
description: "mongoc_gridfs_bucket_open_upload_stream_with_id – Opens a stream for writing to a new file in GridFS for a specified file id."
---

<pre><code>mongoc_stream_t *
mongoc_gridfs_bucket_open_upload_stream_with_id (mongoc_gridfs_bucket_t *bucket,
                                                 const bson_value_t *file_id,
                                                 const char *filename,
                                                 const bson_t *opts,
                                                 bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bucket</b>: A mongoc_gridfs_bucket_t.</li> <li><b>file_id</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the id of the created file.</li> <li><b>filename</b>: The name of the file to create.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; or <b>NULL</b>.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive any error or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>chunkSizeBytes</b>: An <b>int32</b> chunk size to use for this file. Overrides the <b>chunkSizeBytes</b> set on <b>bucket</b>.</li> <li><b>metadata</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; representing metadata to include with the file.</li>
</ul><h2>DESCRIPTION</h2>
<p>Opens a stream for writing to a new file in GridFS for a specified file id. To have libmongoc generate an id, use mongoc_gridfs_bucket_open_upload_stream().</p> <h2>RETURNS</h2>
<p>A mongoc_stream_t that can be written to or <b>NULL</b> on failure. Errors on this stream can be retrieved with mongoc_gridfs_bucket_stream_error(). After calling mongoc_stream_close() the file is completely written in GridFS.</p>
<p><b>See also:</b></p> <pre>mongoc_gridfs_bucket_open_upload_stream()</pre>

<pre>mongoc_gridfs_bucket_stream_error()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
