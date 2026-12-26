---
title: "mongoc_gridfs_file_t(3)"
name: "mongoc_gridfs_file_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_t/"
description: "mongoc_gridfs_file_t – This structure provides a MongoDB GridFS file abstraction."
---

<pre><code>typedef struct _mongoc_gridfs_file_t mongoc_gridfs_file_t;</code></pre><h2>DESCRIPTION</h2>
<p>This structure provides a MongoDB GridFS file abstraction. It provides several APIs.</p> <ul> <li>readv, writev, seek, and tell.</li> <li>General file metadata such as filename and length.</li> <li>GridFS metadata such as md5, filename, content_type, aliases, metadata, chunk_size, and upload_date.</li>
</ul><h2>THREAD SAFETY</h2>
<p>This structure is NOT thread-safe and should only be used from one thread at a time.</p> <h2>RELATED</h2> <ul> <li>mongoc_client_t</li> <li>mongoc_gridfs_t</li> <li>mongoc_gridfs_file_list_t</li> <li>mongoc_gridfs_file_opt_t</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
