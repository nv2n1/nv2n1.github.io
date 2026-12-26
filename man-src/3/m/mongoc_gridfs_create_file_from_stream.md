---
title: "mongoc_gridfs_create_file_from_stream(3)"
name: "mongoc_gridfs_create_file_from_stream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_create_file_from_stream/"
description: "mongoc_gridfs_create_file_from_stream – This function shall create a new mongoc_gridfs_file_t and fill it with the contents of stream."
---

<pre><code>mongoc_gridfs_file_t *
mongoc_gridfs_create_file_from_stream (mongoc_gridfs_t *gridfs,
                                       mongoc_stream_t *stream,
                                       mongoc_gridfs_file_opt_t *opt);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>gridfs</b>: A mongoc_gridfs_t.</li> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>opt</b>: A mongoc_gridfs_file_opt_t to specify file options.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall create a new mongoc_gridfs_file_t and fill it with the contents of <b>stream</b>. Note that this function will read from <b>stream</b> until End of File, making it best suited for file-backed streams.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_gridfs_file_t that should be freed with mongoc_gridfs_file_destroy() when no longer in use. Returns NULL and logs an error message if there is a network or server error writing data to the MongoDB server.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
