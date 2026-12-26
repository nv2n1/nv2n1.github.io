---
title: "mongoc_socket_bind(3)"
name: "mongoc_socket_bind"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_bind/"
description: "mongoc_socket_bind – This function is a wrapper around the BSD socket bind() interface."
---

<pre><code>int
mongoc_socket_bind (mongoc_socket_t *sock,
                    const struct sockaddr *addr,
                    mongoc_socklen_t addrlen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>addr</b>: A struct sockaddr.</li> <li><b>addrlen</b>: A mongoc_socklen_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is a wrapper around the BSD socket <b>bind()</b> interface. It provides better portability between UNIX-like and Microsoft Windows platforms.</p> <h2>RETURNS</h2>
<p>0 on success, -1 on failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
