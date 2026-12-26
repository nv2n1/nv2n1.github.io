---
title: "mongoc_socket_setsockopt(3)"
name: "mongoc_socket_setsockopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_setsockopt/"
description: "mongoc_socket_setsockopt – This is a helper function for setsockopt()."
---

<pre><code>int
mongoc_socket_setsockopt (mongoc_socket_t *sock,
                          int level,
                          int optname,
                          const void *optval,
                          mongoc_socklen_t optlen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>level</b>: A sockopt level.</li> <li><b>optname</b>: A sockopt name.</li> <li><b>optval</b>: A the value for the sockopt.</li> <li><b>optlen</b>: A mongoc_socklen_t that contains the length of optval.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a helper function for <b>setsockopt()</b>.</p> <h2>RETURNS</h2>
<p>0 on success, -1 on failure and errno is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
