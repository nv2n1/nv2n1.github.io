---
title: "mongoc_client_get_gridfs(3)"
name: "mongoc_client_get_gridfs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_gridfs/"
description: "mongoc_client_get_gridfs – The mongoc_client_get_gridfs() function shall create a new mongoc_gridfs_t."
---

<pre><code>mongoc_gridfs_t *
mongoc_client_get_gridfs (mongoc_client_t *client,
                          const char *db,
                          const char *prefix,
                          bson_error_t *error);</code></pre><p>The mongoc_client_get_gridfs() function shall create a new mongoc_gridfs_t. The db parameter is the name of the database which the gridfs instance should exist in. The prefix parameter corresponds to the gridfs collection namespacing; its default is "fs", thus the default GridFS collection names are "fs.files" and "fs.chunks".</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>db</b>: The database name.</li> <li><b>prefix</b>: Optional prefix for gridfs collection names or <b>NULL</b>.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>On success, returns a mongoc_gridfs_t you must free with mongoc_gridfs_destroy(). Returns <b>NULL</b> upon failure and sets <b>error</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
