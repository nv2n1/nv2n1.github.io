---
title: "mongoc_gridfs_file_get_upload_date(3)"
name: "mongoc_gridfs_file_get_upload_date"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_get_upload_date/"
description: "mongoc_gridfs_file_get_upload_date – Fetches the specified upload date of the gridfs file in milliseconds since the UNIX epoch."
---

<pre><code>int64_t
mongoc_gridfs_file_get_upload_date (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the specified upload date of the gridfs file in milliseconds since the UNIX epoch.</p> <h2>RETURNS</h2>
<p>A signed int64 with the upload date in milliseconds since the UNIX epoch.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
