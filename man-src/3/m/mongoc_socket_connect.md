---
title: "mongoc_socket_connect(3)"
name: "mongoc_socket_connect"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_connect/"
description: "mongoc_socket_connect – This function is a wrapper around the BSD socket connect() interface."
---

<pre><code>int
mongoc_socket_connect (mongoc_socket_t *sock,
                       const struct sockaddr *addr,
                       mongoc_socklen_t addrlen,
                       int64_t expire_at);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>addr</b>: A struct sockaddr.</li> <li><b>addrlen</b>: A mongoc_socklen_t.</li> <li><b>expire_at</b>: A int64_t containing the absolute timeout using the monotonic clock.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is a wrapper around the BSD socket <b>connect()</b> interface. It provides better portability between UNIX-like and Microsoft Windows platforms.</p>
<p>This function performs a socket connection but will fail if <b>expire_at</b> has been reached by the monotonic clock. Keep in mind that this is an absolute timeout in milliseconds. You should add your desired timeout to <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt;.</p> <h2>RETURNS</h2>
<p>0 if successful, -1 on failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
