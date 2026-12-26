---
title: "mongoc_gridfs_file_save(3)"
name: "mongoc_gridfs_file_save"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_save/"
description: "mongoc_gridfs_file_save – Saves modifications to file to the MongoDB server."
---

<pre><code>bool
mongoc_gridfs_file_save (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Saves modifications to <b>file</b> to the MongoDB server.</p>
<p>If an error occurred, false is returned and the error can be retrieved with mongoc_gridfs_file_error().</p>
<p>Modifying GridFS files is NOT thread-safe. Only one thread or process can access a GridFS file while it is being modified.</p> <h2>RETURNS</h2>
<p>Returns true if successful, otherwise false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
