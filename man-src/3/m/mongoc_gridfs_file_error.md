---
title: "mongoc_gridfs_file_error(3)"
name: "mongoc_gridfs_file_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_error/"
description: "mongoc_gridfs_file_error – This function checks to see if there has been an error associated with the last operation upon file."
---

<pre><code>bool
mongoc_gridfs_file_error (mongoc_gridfs_file_t *file, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function checks to see if there has been an error associated with the last operation upon <b>file</b>.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns false if there has been no registered error, otherwise true and error is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
