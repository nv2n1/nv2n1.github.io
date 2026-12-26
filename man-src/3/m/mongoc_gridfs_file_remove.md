---
title: "mongoc_gridfs_file_remove(3)"
name: "mongoc_gridfs_file_remove"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_remove/"
description: "mongoc_gridfs_file_remove – Removes file and its data chunks from the MongoDB server."
---

<pre><code>bool
mongoc_gridfs_file_remove (mongoc_gridfs_file_t *file, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Removes <b>file</b> and its data chunks from the MongoDB server.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
