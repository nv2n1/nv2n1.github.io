---
title: "mongoc_gridfs_bucket_stream_error(3)"
name: "mongoc_gridfs_bucket_stream_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_stream_error/"
description: "mongoc_gridfs_bucket_stream_error – Retrieves an error for a GridFS stream if one exists."
---

<pre><code>bool
mongoc_gridfs_bucket_stream_error (mongoc_stream_t *stream,
                                   bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t created by mongoc_gridfs_bucket_open_upload_stream(), mongoc_gridfs_bucket_open_upload_stream_with_id(), or mongoc_gridfs_bucket_open_download_stream().</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive the possible error.</li>
</ul><h2>DESCRIPTION</h2>
<p>Retrieves an error for a GridFS stream if one exists.</p> <h2>RETURNS</h2>
<p>True if an error occurred on the stream and sets <b>error</b>. False otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_gridfs_bucket_open_upload_stream()</pre>

<pre>mongoc_gridfs_bucket_open_upload_stream_with_id()</pre>

<pre>mongoc_gridfs_bucket_open_download_stream()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
