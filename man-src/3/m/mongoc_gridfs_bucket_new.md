---
title: "mongoc_gridfs_bucket_new(3)"
name: "mongoc_gridfs_bucket_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_bucket_new/"
description: "mongoc_gridfs_bucket_new – Creates a new mongoc_gridfs_bucket_t."
---

<pre><code>mongoc_gridfs_bucket_t *
mongoc_gridfs_bucket_new (mongoc_database_t *db,
                          const bson_t *opts,
                          const mongoc_read_prefs_t *read_prefs,
                          bson_error_t* error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>db</b>: A mongoc_database_t.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; or <b>NULL</b></li> <li><b>read_prefs</b>: A mongoc_read_prefs_t used for read operations or <b>NULL</b> to inherit read preferences from <b>db</b>.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>bucketName</b>: A UTF-8 string used as the prefix to the GridFS &quot;chunks&quot; and &quot;files&quot; collections. Defaults to &quot;fs&quot;. The bucket name, together with the database and suffix collections must not exceed 120 characters. See the manual for the max namespace length &lt;https://www.mongodb.com/docs/manual/reference/limits/#Namespace-Length&gt;.</li> <li><b>chunkSizeBytes</b>: An <b>int32</b> representing the chunk size. Defaults to 255KB.</li> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>readConcern</b>: Construct a mongoc_read_concern_t and use mongoc_read_concern_append() to add the read concern to <b>opts</b>. See the example code for mongoc_client_read_command_with_opts(). Read concern requires MongoDB 3.2 or later, otherwise an error is returned.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new mongoc_gridfs_bucket_t. Use this handle to perform GridFS operations.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_gridfs_bucket_t that should be freed with mongoc_gridfs_bucket_destroy() or <b>NULL</b> on failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
