---
title: "mongoc_gridfs_remove_by_filename(3)"
name: "mongoc_gridfs_remove_by_filename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_remove_by_filename/"
description: "mongoc_gridfs_remove_by_filename – Removes all files matching filename and their data chunks from the MongoDB server."
---

<pre><code>bool
mongoc_gridfs_remove_by_filename (mongoc_gridfs_t *gridfs,
                                  const char *filename,
                                  bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>filename</b>: A UTF-8 encoded string containing the filename.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Removes all files matching <b>filename</b> and their data chunks from the MongoDB server.</p> <h2>RETURNS</h2>
<p>Returns true if successful, including when no files match. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
