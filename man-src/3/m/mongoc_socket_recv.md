---
title: "mongoc_socket_recv(3)"
name: "mongoc_socket_recv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_recv/"
description: "mongoc_socket_recv – This function performs a recv() on the underlying socket."
---

<pre><code>ssize_t
mongoc_socket_recv (mongoc_socket_t *sock,
                    void *buf,
                    size_t buflen,
                    int flags,
                    int64_t expire_at);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>buf</b>: A buffer to read into.</li> <li><b>buflen</b>: A size_t with the number of bytes to receive.</li> <li><b>flags</b>: flags for <b>recv()</b>.</li> <li><b>expire_at</b>: A int64_t with the time to expire in monotonic time using <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt;, which is in microseconds.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function performs a <b>recv()</b> on the underlying socket.</p> <h2>RETURNS</h2>
<p>The number of bytes received on success, 0 on stream closed, and -1 if there was a failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
