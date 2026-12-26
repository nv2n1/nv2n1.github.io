---
title: "mongoc_server_description_host(3)"
name: "mongoc_server_description_host"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_host/"
description: "mongoc_server_description_host – Return the server's host and port."
---

<pre><code>const mongoc_host_list_t *
mongoc_server_description_host (const mongoc_server_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_server_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the server's host and port. This object is owned by the server description.</p> <h2>RETURNS</h2>
<p>Changed in version 2.0.0: The return type changed from <b>mongoc_host_list_t *</b> to <b>const mongoc_host_list_t *</b>.</p>

<p>A reference to the server description's mongoc_host_list_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
