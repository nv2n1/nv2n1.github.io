---
title: "mongoc_gridfs_file_set_metadata(3)"
name: "mongoc_gridfs_file_set_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_metadata/"
description: "mongoc_gridfs_file_set_metadata – Sets the metadata associated with file."
---

<pre><code>void
mongoc_gridfs_file_set_metadata (mongoc_gridfs_file_t *file,
                                 const bson_t *metadata);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>bson</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing metadata for <b>file</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the metadata associated with <b>file</b>.</p>
<p>You need to call mongoc_gridfs_file_save() to persist this change.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
