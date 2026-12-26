---
title: "mongoc_gridfs_file_tell(3)"
name: "mongoc_gridfs_file_tell"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_tell/"
description: "mongoc_gridfs_file_tell – This function returns the current position indicator within file."
---

<pre><code>uint64_t
mongoc_gridfs_file_tell (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns the current position indicator within <b>file</b>.</p> <h2>RETURNS</h2>
<p>Returns a file position as an unsigned 64-bit integer.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
