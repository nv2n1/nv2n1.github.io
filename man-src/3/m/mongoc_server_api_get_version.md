---
title: "mongoc_server_api_get_version(3)"
name: "mongoc_server_api_get_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_get_version/"
description: "mongoc_server_api_get_version – Fetch the declared API version as from a mongoc_server_api_t."
---

<pre><code>mongoc_server_api_version_t
mongoc_server_api_get_version (const mongoc_server_api_t *api);</code></pre><p>Fetch the declared API version as from a mongoc_server_api_t.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>api</b>: A mongoc_server_api_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns a mongoc_server_api_version_t with the API version declare in the mongoc_server_api_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
