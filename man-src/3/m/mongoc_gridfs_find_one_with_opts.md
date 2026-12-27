---
title: "mongoc_gridfs_find_one_with_opts(3)"
name: "mongoc_gridfs_find_one_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_find_one_with_opts/"
description: "mongoc_gridfs_find_one_with_opts – Find the first GridFS file matching filter."
---

<pre><code>mongoc_gridfs_file_t *
mongoc_gridfs_find_one_with_opts (mongoc_gridfs_t *gridfs,
                                  const bson_t *filter,
                                  const bson_t *opts,
                                  bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>filter</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to execute.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; query options, including sort order and which fields to return. Can be <b>NULL</b>.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Find the first GridFS file matching <b>filter</b>. If there is an error, NULL is returned and <b>error</b> is filled out; if there is no error but no matching file is found, NULL is returned and the error code and domain are 0.</p>
<p>See mongoc_collection_find_with_opts() for a description of the <b>filter</b> and <b>opts</b> parameters.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated mongoc_gridfs_file_t if successful. You must free the resulting file with mongoc_gridfs_file_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
