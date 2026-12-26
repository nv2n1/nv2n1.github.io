---
title: "mongoc_gridfs_destroy(3)"
name: "mongoc_gridfs_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_destroy/"
description: "mongoc_gridfs_destroy – This function shall destroy the gridfs structure referenced by gridfs and any resources associated with the gridfs."
---

<pre><code>void
mongoc_gridfs_destroy (mongoc_gridfs_t *gridfs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>gridfs</b>: A mongoc_gridfs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall destroy the gridfs structure referenced by <b>gridfs</b> and any resources associated with the gridfs. Does nothing if <b>gridfs</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
