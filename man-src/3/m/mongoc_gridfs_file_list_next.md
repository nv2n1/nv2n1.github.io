---
title: "mongoc_gridfs_file_list_next(3)"
name: "mongoc_gridfs_file_list_next"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_list_next/"
description: "mongoc_gridfs_file_list_next – This function shall iterate the underlying gridfs file list, returning the next file each iteration."
---

<pre><code>mongoc_gridfs_file_t *
mongoc_gridfs_file_list_next (mongoc_gridfs_file_list_t *list);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>list</b>: A mongoc_gridfs_file_list_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall iterate the underlying gridfs file list, returning the next file each iteration. This is a blocking function.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_gridfs_file_t that should be freed with mongoc_gridfs_file_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
