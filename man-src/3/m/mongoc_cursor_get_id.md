---
title: "mongoc_cursor_get_id(3)"
name: "mongoc_cursor_get_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_get_id/"
description: "mongoc_cursor_get_id – Retrieves the cursor id used by the server to track the cursor."
---

<pre><code>int64_t
mongoc_cursor_get_id (const mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the cursor id used by the server to track the cursor.</p>
<p>This number is zero until the driver actually uses a server when executing the query, and after it has fetched all results from the server.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
