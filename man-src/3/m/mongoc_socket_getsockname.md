---
title: "mongoc_socket_getsockname(3)"
name: "mongoc_socket_getsockname"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_getsockname/"
description: "mongoc_socket_getsockname – Retrieves the socket name for sock."
---

<pre><code>int
mongoc_socket_getsockname (mongoc_socket_t *sock,
                           struct sockaddr *addr,
                           mongoc_socklen_t *addrlen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>addr</b>: A struct sockaddr.</li> <li><b>addrlen</b>: A mongoc_socklen_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Retrieves the socket name for <b>sock</b>. The result is stored in <b>addr</b>. <b>addrlen</b> should be the size of the <b>addr</b> when calling this.</p> <h2>RETURNS</h2>
<p>0 if successful, otherwise -1 and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
