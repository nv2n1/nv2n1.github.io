---
title: "mongoc_server_api_copy(3)"
name: "mongoc_server_api_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_copy/"
description: "mongoc_server_api_copy – Creates a deep copy of api."
---

<pre><code>mongoc_server_api_t *
mongoc_server_api_copy (const mongoc_server_api_t *api);</code></pre><p>Creates a deep copy of api.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>api</b>: A mongoc_server_api_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns a newly allocated copy of <b>api</b> that must be freed with mongoc_server_api_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
