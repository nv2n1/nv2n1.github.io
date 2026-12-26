---
title: "mongoc_stream_gridfs_new(3)"
name: "mongoc_stream_gridfs_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_gridfs_new/"
description: "mongoc_stream_gridfs_new – A newly allocated mongoc_stream_t if successful, otherwise NULL."
---

<pre><code>mongoc_stream_t *
mongoc_stream_gridfs_new (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><p>This function shall create a new mongoc_stream_t to read from and write to a GridFS file. GridFS files are created with mongoc_gridfs_create_file() or mongoc_gridfs_create_file_from_stream().</p>
<p>This function does not transfer ownership of <b>file</b>. Therefore, <b>file</b> must remain valid for the lifetime of this stream.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_stream_t if successful, otherwise <b>NULL</b>.</p>
<p>Note, the returned stream ignores read and write timeouts passed to mongoc_stream_readv(), mongoc_stream_writev(), and so on. It uses the &quot;socketTimeoutMS&quot; and &quot;connectTimeoutMS&quot; values from the MongoDB URI.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
