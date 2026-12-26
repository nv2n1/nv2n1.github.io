---
title: "mongoc_socket_listen(3)"
name: "mongoc_socket_listen"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_listen/"
description: "mongoc_socket_listen – This function is similar to the BSD sockets listen() function."
---

<pre><code>int
mongoc_socket_listen (mongoc_socket_t *sock, unsigned int backlog);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>backlog</b>: An int containing max backlog size.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is similar to the BSD sockets <b>listen()</b> function. It is meant for socket servers.</p> <h2>RETURNS</h2>
<p>0 on success, -1 on failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
