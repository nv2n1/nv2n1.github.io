---
title: "mongoc_gridfs_file_get_metadata(3)"
name: "mongoc_gridfs_file_get_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_get_metadata/"
description: "mongoc_gridfs_file_get_metadata – Fetches a bson document containing the metadata for the gridfs file."
---

<pre><code>const bson_t *
mongoc_gridfs_file_get_metadata (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches a bson document containing the metadata for the gridfs file.</p> <h2>RETURNS</h2>
<p>Returns a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
