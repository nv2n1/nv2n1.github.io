---
title: "mongoc_gridfs_file_readv(3)"
name: "mongoc_gridfs_file_readv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_readv/"
description: "mongoc_gridfs_file_readv – This function performs a scattered read from file, potentially blocking to read from the MongoDB server."
---

<pre><code>ssize_t
mongoc_gridfs_file_readv (mongoc_gridfs_file_t *file,
                          mongoc_iovec_t *iov,
                          size_t iovcnt,
                          size_t min_bytes,
                          uint32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>iov</b>: An array of mongoc_iovec_t.</li> <li><b>iovcnt</b>: The number of elements in <b>iov</b>.</li> <li><b>min_bytes</b>: The minimum number of bytes that must be read or an error will be synthesized.</li> <li><b>timeout_msec</b>: Unused.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function performs a scattered read from <b>file</b>, potentially blocking to read from the MongoDB server.</p>
<p>The <b>timeout_msec</b> parameter is unused.</p> <h2>RETURNS</h2>
<p>Returns the number of bytes read, or -1 on failure. Use mongoc_gridfs_file_error() to retrieve error details.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
