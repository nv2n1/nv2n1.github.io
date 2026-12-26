---
title: "mongoc_gridfs_file_set_md5(3)"
name: "mongoc_gridfs_file_set_md5"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_md5/"
description: "mongoc_gridfs_file_set_md5 – Sets the MD5 checksum for file."
---

<pre><code>void
mongoc_gridfs_file_set_md5 (mongoc_gridfs_file_t *file, const char *md5);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>str</b>: A string containing the MD5 of the file.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the MD5 checksum for <b>file</b>.</p>
<p>You need to call mongoc_gridfs_file_save() to persist this change.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
