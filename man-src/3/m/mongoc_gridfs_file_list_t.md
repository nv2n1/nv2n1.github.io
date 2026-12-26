---
title: "mongoc_gridfs_file_list_t(3)"
name: "mongoc_gridfs_file_list_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_list_t/"
description: "mongoc_gridfs_file_list_t provides a gridfs file list abstraction."
---

<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_gridfs_file_list_t mongoc_gridfs_file_list_t;</code></pre><h2>DESCRIPTION</h2>
<p><b>mongoc_gridfs_file_list_t</b> provides a gridfs file list abstraction. It provides iteration and basic marshalling on top of a regular mongoc_collection_find_with_opts() style query. In interface, it's styled after mongoc_cursor_t.</p> <h2>EXAMPLE</h2> 
<pre>mongoc_gridfs_file_list_t *list;
mongoc_gridfs_file_t *file;
list = mongoc_gridfs_find_with_opts (gridfs, query, NULL);
while ((file = mongoc_gridfs_file_list_next (list))) {
   do_something (file);
   mongoc_gridfs_file_destroy (file);
}
mongoc_gridfs_file_list_destroy (list);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
