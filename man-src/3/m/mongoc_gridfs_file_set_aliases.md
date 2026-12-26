---
title: "mongoc_gridfs_file_set_aliases(3)"
name: "mongoc_gridfs_file_set_aliases"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_set_aliases/"
description: "mongoc_gridfs_file_set_aliases – Sets the aliases for a gridfs file."
---

<pre><code>void
mongoc_gridfs_file_set_aliases (mongoc_gridfs_file_t *file, const bson_t *bson);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>bson</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the aliases.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the aliases for a gridfs file.</p>
<p>You need to call mongoc_gridfs_file_save() to persist this change.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
