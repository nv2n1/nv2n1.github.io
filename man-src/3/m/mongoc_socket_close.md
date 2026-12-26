---
title: "mongoc_socket_close(3)"
name: "mongoc_socket_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_close/"
description: "mongoc_socket_close – This function is a wrapper around the BSD socket shutdown() and close() functions, and their Windows equivalents."
---

<pre><code>int
mongoc_socket_close (mongoc_socket_t *socket);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>socket</b>: A mongoc_socket_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function is a wrapper around the BSD socket <b>shutdown()</b> and <b>close()</b> functions, and their Windows equivalents. The socket is shut down only if the current process is the same as the process that opened the socket. Regardless, the socket is then closed.</p> <h2>RETURNS</h2>
<p>0 on success, -1 on failure to close the socket. On failure, the socket's errno is set; retrieve it with mongoc_socket_errno().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
