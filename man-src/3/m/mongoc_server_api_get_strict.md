---
title: "mongoc_server_api_get_strict(3)"
name: "mongoc_server_api_get_strict"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_get_strict/"
description: "mongoc_server_api_get_strict – Returns the value of the strict flag for the mongoc_server_api_t."
---

<pre><code>const mongoc_optional_t *
mongoc_server_api_get_strict (const mongoc_server_api_t *api);</code></pre><p>Returns the value of the strict flag for the mongoc_server_api_t.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>api</b>: A mongoc_server_api_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns a mongoc_optional_t indicating whether the strict flag was set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
