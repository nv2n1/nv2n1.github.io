---
title: "mongoc_socket_accept(3)"
name: "mongoc_socket_accept"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_accept/"
description: "mongoc_socket_accept – This function is a wrapper around the BSD socket accept() interface."
---

<pre><code>mongoc_socket_t *
mongoc_socket_accept (mongoc_socket_t *sock,
                      int64_t expire_at);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>sock</b>: A mongoc_socket_t.</li> <li><b>expire_at</b>: An int64_t containing a timeout in milliseconds.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is a wrapper around the BSD socket <b>accept()</b> interface. It allows for more portability between UNIX-like and Microsoft Windows platforms.</p> <h2>RETURNS</h2>
<p>NULL upon failure to accept or timeout. A newly allocated <b>mongoc_socket_t</b> that should be released with mongoc_socket_destroy() on success.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
