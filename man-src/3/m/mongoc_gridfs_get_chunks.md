---
title: "mongoc_gridfs_get_chunks(3)"
name: "mongoc_gridfs_get_chunks"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_get_chunks/"
description: "mongoc_gridfs_get_chunks – Returns a mongoc_collection_t that contains the chunks for files."
---

<pre><code>mongoc_collection_t *
mongoc_gridfs_get_chunks (mongoc_gridfs_t *gridfs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>gridfs</b>: A mongoc_gridfs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a mongoc_collection_t that contains the chunks for files. This instance is owned by the mongoc_gridfs_t instance and should not be modified or freed.</p> <h2>RETURNS</h2>
<p>Returns a mongoc_collection_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
