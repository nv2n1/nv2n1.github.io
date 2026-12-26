---
title: "mongoc_socket_errno(3)"
name: "mongoc_socket_errno"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_errno/"
description: "mongoc_socket_errno – This function returns the currently captured errno for a socket."
---

<pre><code>int
mongoc_socket_errno (mongoc_socket_t *sock);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>sock</b>: A mongoc_socket_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns the currently captured <b>errno</b> for a socket. This may be useful to check was the last errno was after another function call has been made that clears the threads errno variable.</p> <h2>RETURNS</h2>
<p>0 if there is no error, otherwise a specific errno.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
