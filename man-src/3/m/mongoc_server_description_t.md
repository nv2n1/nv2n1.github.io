---
title: "mongoc_server_description_t(3)"
name: "mongoc_server_description_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_t/"
description: "Server description"
---

<p>Server description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mongoc/mongoc.h&gt;
typedef struct _mongoc_server_description_t mongoc_server_description_t</code></pre><p>mongoc_server_description_t holds information about a mongod or mongos the driver is connected to.</p><h2>LIFECYCLE</h2>
<p>Clean up a <b>mongoc_server_description_t</b> with mongoc_server_description_destroy() when necessary.</p>
<p>Applications receive a temporary reference to a <b>mongoc_server_description_t</b> as a parameter to an SDAM Monitoring callback that must not be destroyed. See Introduction to Application Performance Monitoring.</p>
<p><b>See also:</b></p> <pre>mongoc_client_get_server_descriptions().</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
