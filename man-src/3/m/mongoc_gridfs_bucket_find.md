---
title: "mongoc_gridfs_bucket_find(3)"
name: "mongoc_gridfs_bucket_find"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_find/"
description: "mongoc_gridfs_bucket_find – Finds file documents from the bucket's files collection."
---

<pre><code>mongoc_cursor_t *
mongoc_gridfs_bucket_find (mongoc_gridfs_bucket_t *bucket,
                           const bson_t *filter,
                           const bson_t *opts);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bucket</b>: A mongoc_gridfs_bucket_t.</li> <li><b>filter</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to execute.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; for query options, supporting all options in mongoc_collection_find_with_opts() excluding <b>sessionId</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Finds file documents from the bucket's <b>files</b> collection.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_cursor_t that must be freed with mongoc_cursor_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
