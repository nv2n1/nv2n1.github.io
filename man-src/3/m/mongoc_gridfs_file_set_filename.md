---
title: "mongoc_gridfs_file_set_filename(3)"
name: "mongoc_gridfs_file_set_filename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_filename/"
description: "mongoc_gridfs_file_set_filename – Sets the filename for file."
---

<pre><code>void
mongoc_gridfs_file_set_filename (mongoc_gridfs_file_t *file,
                                 const char *filename);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>str</b>: A UTF-8 encoded string containing the filename.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the filename for <b>file</b>.</p>
<p>You need to call mongoc_gridfs_file_save() to persist this change.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
