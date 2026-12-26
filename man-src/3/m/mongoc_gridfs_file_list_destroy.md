---
title: "mongoc_gridfs_file_list_destroy(3)"
name: "mongoc_gridfs_file_list_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_list_destroy/"
description: "mongoc_gridfs_file_list_destroy – Frees a mongoc_gridfs_file_list_t and releases any associated resources."
---

<pre><code>void
mongoc_gridfs_file_list_destroy (mongoc_gridfs_file_list_t *list);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>list</b>: A mongoc_gridfs_file_list_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees a <b>mongoc_gridfs_file_list_t</b> and releases any associated resources. Does nothing if <b>list</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
