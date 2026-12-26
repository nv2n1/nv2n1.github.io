---
title: "mongoc_socket_getnameinfo(3)"
name: "mongoc_socket_getnameinfo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_getnameinfo/"
description: "mongoc_socket_getnameinfo – This is a helper around getting the local name of a socket."
---

<pre><code>char *
mongoc_socket_getnameinfo (mongoc_socket_t *sock);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>sock</b>: A mongoc_socket_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a helper around getting the local name of a socket. It is a wrapper around <b>getpeername()</b> and <b>getnameinfo()</b>.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with <b>bson_free()</b> &lt;https://www.mongoc.org/libbson/current/bson_free.html&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
