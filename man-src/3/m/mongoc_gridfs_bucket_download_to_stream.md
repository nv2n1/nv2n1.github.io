---
title: "mongoc_gridfs_bucket_download_to_stream(3)"
name: "mongoc_gridfs_bucket_download_to_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_download_to_stream/"
description: "mongoc_gridfs_bucket_download_to_stream – Reads from the GridFS file and writes to the destination stream."
---

<pre><code>bool
mongoc_gridfs_bucket_download_to_stream (mongoc_gridfs_bucket_t *bucket,
                                         const bson_value_t *file_id,
                                         mongoc_stream_t *destination,
                                         bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bucket</b>: A mongoc_gridfs_bucket_t.</li> <li><b>file_id</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; of the id of the file to download.</li> <li><b>destination</b>: A mongoc_stream_t which receives data from the downloaded file.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive any error or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Reads from the GridFS file and writes to the <b>destination</b> stream.</p>
<p>Writes the full contents of the file to the <b>destination</b> stream. The <b>destination</b> stream is not closed after calling mongoc_gridfs_bucket_download_to_stream(); call mongoc_stream_close() after.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>RETURNS</h2>
<p>True if the operation succeeded. False otherwise, and sets <b>error</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_file_new() and mongoc_stream_file_new_for_path(), which can be used to create a destination stream from a file.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
