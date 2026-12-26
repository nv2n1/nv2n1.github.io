---
title: "mongoc_gridfs_file_get_content_type(3)"
name: "mongoc_gridfs_file_get_content_type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_get_content_type/"
description: "mongoc_gridfs_file_get_content_type – Fetches the content type specified for the underlying file."
---

<pre><code>const char *
mongoc_gridfs_file_get_content_type (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the content type specified for the underlying file.</p> <h2>RETURNS</h2>
<p>Returns a string which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
