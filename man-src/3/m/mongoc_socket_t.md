---
title: "mongoc_socket_t(3)"
name: "mongoc_socket_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_t/"
description: "Portable socket abstraction"
---

<p>Portable socket abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_socket_t mongoc_socket_t</code></pre><h2>SYNOPSIS</h2>
<p>This structure provides a socket abstraction that is friendlier for portability than BSD sockets directly. Inconsistencies between Linux, various BSDs, Solaris, and Windows are handled here.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
