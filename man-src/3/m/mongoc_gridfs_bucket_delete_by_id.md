---
title: "mongoc_gridfs_bucket_delete_by_id(3)"
name: "mongoc_gridfs_bucket_delete_by_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_delete_by_id/"
description: "mongoc_gridfs_bucket_delete_by_id – Deletes a file and its contents from GridFS."
---

<pre><code>bool
mongoc_gridfs_bucket_delete_by_id (mongoc_gridfs_bucket_t *bucket,
                                   const bson_value_t *file_id,
                                   bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bucket</b>: A mongoc_gridfs_bucket_t.</li> <li><b>file_id</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; of the id of the file to delete.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive any error or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Deletes a file and its contents from GridFS.</p> <h2>RETURNS</h2>
<p>True if the operation succeeded. False otherwise, and sets <b>error</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
