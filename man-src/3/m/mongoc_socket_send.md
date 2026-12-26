---
title: "mongoc_socket_send(3)"
name: "mongoc_socket_send"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_send/"
description: "mongoc_socket_send – Sends buflen bytes in buf to the destination."
---

<pre><code>ssize_t
mongoc_socket_send (mongoc_socket_t *sock,
                    const void *buf,
                    size_t buflen,
                    int64_t expire_at);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>buf</b>: A buffer to send.</li> <li><b>buflen</b>: A size_t with the number of bytes in buf.</li> <li><b>expire_at</b>: A int64_t with an absolute timeout for the operation or 0. The timeout is in monotonic time using microseconds. You can retrieve the current monotonic time with <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sends buflen bytes in buf to the destination. If a timeout expired, the number of bytes sent will be returned or -1 if no bytes were sent.</p> <h2>RETURNS</h2>
<p>-1 on failure and errno is set, or the number of bytes sent.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
