---
title: "mongoc_gridfs_file_opt_t(3)"
name: "mongoc_gridfs_file_opt_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_opt_t/"
description: "mongoc_gridfs_file_opt_t – This structure contains options that can be set on a mongoc_gridfs_file_t."
---

<pre><code>typedef struct {
   const char *md5;
   const char *filename;
   const char *content_type;
   const bson_t *aliases;
   const bson_t *metadata;
   uint32_t chunk_size;
} mongoc_gridfs_file_opt_t;</code></pre><h2>DESCRIPTION</h2>
<p>This structure contains options that can be set on a mongoc_gridfs_file_t. It can be used by various functions when creating a new gridfs file.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
