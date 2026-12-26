---
title: "mongoc_stream_readv(3)"
name: "mongoc_stream_readv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_readv/"
description: "mongoc_stream_readv – >= 0 on success, -1 on failure and errno is set."
---

<pre><code>ssize_t
mongoc_stream_readv (mongoc_stream_t *stream,
                     mongoc_iovec_t *iov,
                     size_t iovcnt,
                     size_t min_bytes,
                     int32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>iov</b>: A vector of mongoc_iovec_t.</li> <li><b>iovcnt</b>: The number of items in <b>iov</b>.</li> <li><b>min_bytes</b>: The minimum number of bytes to read or failure will be indicated.</li> <li><b>timeout_msec</b>: A timeout in milliseconds, or 0 to indicate non-blocking. A negative value with use the default timeout.</li>
</ul><p>This function is identical to mongoc_stream_read() except that it takes a mongoc_iovec_t to perform gathered I/O.</p>
<p><b>Warning:</b></p> <p>The &quot;default timeout&quot; indicated by a negative value is both unspecified and unrelated to the documented default values for <b>*TimeoutMS</b> URI options. To specify a default timeout value for a <b>*TimeoutMS</b> URI option, use the <b>MONGOC_DEFAULT_*</b> constants defined in <b>mongoc-client.h</b>.</p><h2>RETURNS</h2>
<p><b>&gt;= 0</b> on success, <b>-1</b> on failure and <b>errno</b> is set.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_read()</pre>

<pre>mongoc_stream_write()</pre>

<pre>mongoc_stream_writev()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
