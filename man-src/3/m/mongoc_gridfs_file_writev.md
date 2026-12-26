---
title: "mongoc_gridfs_file_writev(3)"
name: "mongoc_gridfs_file_writev"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_gridfs_file_writev/"
description: "mongoc_gridfs_file_writev – Performs a gathered write to the underlying gridfs file."
---

<pre><code>ssize_t
mongoc_gridfs_file_writev (mongoc_gridfs_file_t *file,
                           const mongoc_iovec_t *iov,
                           size_t iovcnt,
                           uint32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>file</b>: A mongoc_gridfs_file_t.</li> <li><b>iov</b>: An array of mongoc_iovec_t.</li> <li><b>iovcnt</b>: The number of elements in <b>iov</b>.</li> <li><b>timeout_msec</b>: Unused.</li>
</ul><h2>DESCRIPTION</h2>
<p>Performs a gathered write to the underlying gridfs file.</p>
<p>The <b>timeout_msec</b> parameter is unused.</p>
<p>Modifying GridFS files is NOT thread-safe. Only one thread or process can access a GridFS file while it is being modified.</p> <h2>RETURNS</h2>
<p>Returns the number of bytes written, or -1 on failure. Use mongoc_gridfs_file_error() to retrieve error details.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
