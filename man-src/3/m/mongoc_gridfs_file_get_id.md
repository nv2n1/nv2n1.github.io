---
title: "mongoc_gridfs_file_get_id(3)"
name: "mongoc_gridfs_file_get_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_get_id/"
description: "mongoc_gridfs_file_get_id – Fetches the id of a gridfs file."
---

<pre><code>const bson_value_t *
mongoc_gridfs_file_get_id (mongoc_gridfs_file_t *file);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>file</b>: A mongoc_gridfs_file_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the id of a gridfs file.</p>
<p>The C Driver always uses an ObjectId for <b>_id</b>, but files created by other drivers may have any type of <b>_id</b>.</p> <h2>RETURNS</h2>
<p>Returns a <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
