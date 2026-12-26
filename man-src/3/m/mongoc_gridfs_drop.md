---
title: "mongoc_gridfs_drop(3)"
name: "mongoc_gridfs_drop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_drop/"
description: "mongoc_gridfs_drop – Requests that an entire GridFS be dropped, including all files associated with it."
---

<pre><code>bool
mongoc_gridfs_drop (mongoc_gridfs_t *gridfs, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Requests that an entire GridFS be dropped, including all files associated with it.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
