---
title: "mongoc_gridfs_file_set_id(3)"
name: "mongoc_gridfs_file_set_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_id/"
description: "mongoc_gridfs_file_set_id – Sets the id of file to any BSON type."
---

<pre><code>bool
mongoc_gridfs_file_set_id (mongoc_gridfs_file_t *file,
                           const bson_value_t *id,
                           bson_error_t error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A :symbol:` mongoc_gridfs_file_t &lt;mongoc_gridfs_file_t&gt;`.</li> <li><b>id</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt;.</li> <li><b>error</b>: A bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the id of <b>file</b> to any BSON type.</p>
<p>If an error occurred, false is returned.</p> <h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and logs an error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
