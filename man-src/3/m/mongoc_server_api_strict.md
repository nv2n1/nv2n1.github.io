---
title: "mongoc_server_api_strict(3)"
name: "mongoc_server_api_strict"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_strict/"
description: "mongoc_server_api_strict – Set whether to be strict about the list of allowed commands in this API version."
---

<pre><code>void
mongoc_server_api_strict (mongoc_server_api_t *api, bool strict);</code></pre><p>Set whether to be strict about the list of allowed commands in this API version.</p><h2>PARAMETERS</h2> <ul> <li><b>api</b>: A mongoc_server_api_t.</li> <li><b>strict</b>: Whether or not to be struct about the list of allowed API commands.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
