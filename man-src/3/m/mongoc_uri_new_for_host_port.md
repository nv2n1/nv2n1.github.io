---
title: "mongoc_uri_new_for_host_port(3)"
name: "mongoc_uri_new_for_host_port"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_new_for_host_port/"
description: "mongoc_uri_new_for_host_port – Creates a new mongoc_uri_t based on the hostname and port provided."
---

<pre><code>mongoc_uri_t *
mongoc_uri_new_for_host_port (const char *hostname, uint16_t port);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>hostname</b>: A string containing the hostname.</li> <li><b>port</b>: A uint16_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new mongoc_uri_t based on the hostname and port provided.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated mongoc_uri_t that should be freed with mongoc_uri_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
