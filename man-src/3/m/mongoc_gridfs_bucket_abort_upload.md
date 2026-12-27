---
title: "mongoc_gridfs_bucket_abort_upload(3)"
name: "mongoc_gridfs_bucket_abort_upload"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_abort_upload/"
description: "mongoc_gridfs_bucket_abort_upload – Aborts the upload of a GridFS upload stream."
---

<pre><code>bool
mongoc_gridfs_bucket_abort_upload (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t created by mongoc_gridfs_bucket_open_upload_stream() or mongoc_gridfs_bucket_open_upload_stream_with_id().</dd>
</dl><h2>DESCRIPTION</h2>
<p>Aborts the upload of a GridFS upload stream.</p> <h2>RETURNS</h2>
<p>True on success. False otherwise, and sets an error on <b>stream</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_gridfs_bucket_open_upload_stream()</pre>

<pre>mongoc_gridfs_bucket_open_upload_stream_with_id()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
