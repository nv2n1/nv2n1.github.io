---
title: "mongoc_socket_new(3)"
name: "mongoc_socket_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_socket_new/"
description: "mongoc_socket_new – Creates a new mongoc_socket_t structure."
---

<pre><code>mongoc_socket_t *
mongoc_socket_new (int domain,
                   int type,
                   int protocol);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>domain</b>: An int containing the address family such as AF_INET.</li> <li><b>type</b>: An int containing the socket type such as SOCK_STREAM.</li> <li><b>protocol</b>: A protocol subset, typically 0.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new <b>mongoc_socket_t</b> structure. This calls <b>socket()</b> underneath to create a network socket.</p> <h2>RETURNS</h2>
<p>A new socket if successful, otherwise <b>NULL</b> and errno is set. The result should be freed with mongoc_socket_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
