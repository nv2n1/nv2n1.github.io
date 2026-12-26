---
title: "mongoc_gridfs_file_get_md5(3)"
name: "mongoc_gridfs_file_get_md5"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_get_md5/"
description: "mongoc_gridfs_file_get_md5 – Fetches the pre-computed MD5 for the underlying gridfs file."
---

<pre><code>const char *
mongoc_gridfs_file_get_md5 (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the pre-computed MD5 for the underlying gridfs file.</p> <h2>RETURNS</h2>
<p>Returns a string that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
