---
title: "mongoc_gridfs_find_with_opts(3)"
name: "mongoc_gridfs_find_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_find_with_opts/"
description: "mongoc_gridfs_find_with_opts – Finds all gridfs files matching filter."
---

<pre><code>mongoc_gridfs_file_list_t *
mongoc_gridfs_find_with_opts (mongoc_gridfs_t *gridfs,
                              const bson_t *filter,
                              const bson_t *opts);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>filter</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to execute.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; query options, including sort order and which fields to return. Can be <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Finds all gridfs files matching <b>filter</b>. You can iterate the matched gridfs files with the resulting file list.</p>
<p>See mongoc_collection_find_with_opts() for a description of the <b>filter</b> and <b>opts</b> parameters.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_gridfs_file_list_t that should be freed with mongoc_gridfs_file_list_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
