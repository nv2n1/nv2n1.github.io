---
title: "mongoc_gridfs_file_destroy(3)"
name: "mongoc_gridfs_file_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_destroy/"
description: "mongoc_gridfs_file_destroy – Destroys the mongoc_gridfs_file_t instance and any resources associated with it."
---

<pre><code>void
mongoc_gridfs_file_destroy (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys the mongoc_gridfs_file_t instance and any resources associated with it. Does nothing if <b>file</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
