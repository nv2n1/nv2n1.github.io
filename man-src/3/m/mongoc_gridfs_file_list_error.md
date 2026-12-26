---
title: "mongoc_gridfs_file_list_error(3)"
name: "mongoc_gridfs_file_list_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_list_error/"
description: "mongoc_gridfs_file_list_error – Fetches any error that has occurred while trying to retrieve the file list."
---

<pre><code>bool
mongoc_gridfs_file_list_error (mongoc_gridfs_file_list_t *list,
                               bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>list</b>: A mongoc_gridfs_file_list_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Fetches any error that has occurred while trying to retrieve the file list.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>false if no error has been registered, otherwise true and error is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
