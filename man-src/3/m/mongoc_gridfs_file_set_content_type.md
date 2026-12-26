---
title: "mongoc_gridfs_file_set_content_type(3)"
name: "mongoc_gridfs_file_set_content_type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_content_type/"
description: "mongoc_gridfs_file_set_content_type – Sets the content type for the gridfs file."
---

<pre><code>void
mongoc_gridfs_file_set_content_type (mongoc_gridfs_file_t *file,
                                     const char *content_type);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>str</b>: A string containing the content type.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the content type for the gridfs file. This should be something like <b>&quot;text/plain&quot;</b>.</p>
<p>You need to call mongoc_gridfs_file_save() to persist this change.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
