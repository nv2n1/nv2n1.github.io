---
title: "mongoc_socket_sendv(3)"
name: "mongoc_socket_sendv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_sendv/"
description: "mongoc_socket_sendv – Sends a vector of buffers to the destination."
---

<pre><code>ssize_t
mongoc_socket_sendv (mongoc_socket_t *sock,
                     mongoc_iovec_t *iov,
                     size_t iovcnt,
                     int64_t expire_at);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>iov</b>: A mongoc_iovec_t.</li> <li><b>iovcnt</b>: A size_t containing the number of elements in iov.</li> <li><b>expire_at</b>: A int64_t with absolute timeout in monotonic time. The monotonic clock is in microseconds and can be fetched using <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sends a vector of buffers to the destination. This uses <b>sendmsg()</b> when available to perform a gathered write. If IOV_MAX is reached, a fallback will be used.</p> <h2>RETURNS</h2>
<p>the number of bytes sent on success, or -1 on failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
