---
title: "mongoc_gridfs_create_file(3)"
name: "mongoc_gridfs_create_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_create_file/"
description: "mongoc_gridfs_create_file – This function shall create a new mongoc_gridfs_file_t."
---

<pre><code>mongoc_gridfs_file_t *
mongoc_gridfs_create_file (mongoc_gridfs_t *gridfs,
                           mongoc_gridfs_file_opt_t *opt);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>opt</b>: A mongoc_gridfs_file_opt_t to specify file options.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall create a new mongoc_gridfs_file_t.</p>
<p>Use mongoc_gridfs_file_writev() to write to the file.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated mongoc_gridfs_file_t that should be freed with mongoc_gridfs_file_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
