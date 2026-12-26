---
title: "mongoc_gridfs_find_one_by_filename(3)"
name: "mongoc_gridfs_find_one_by_filename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_find_one_by_filename/"
description: "mongoc_gridfs_find_one_by_filename – Finds the first file matching the filename specified."
---

<pre><code>mongoc_gridfs_file_t *
mongoc_gridfs_find_one_by_filename (mongoc_gridfs_t *gridfs,
                                    const char *filename,
                                    bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>filename</b>: A UTF-8 encoded string containing the filename.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Finds the first file matching the filename specified. If there is an error, NULL is returned and <b>error</b> is filled out; if there is no error but no matching file is found, NULL is returned and the error code and domain are 0.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated mongoc_gridfs_file_t if successful. You must free the resulting file with mongoc_gridfs_file_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
