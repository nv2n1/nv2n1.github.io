---
title: "mongoc_cursor_get_server_id(3)"
name: "mongoc_cursor_get_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_get_server_id/"
description: "mongoc_cursor_get_server_id – Retrieves the opaque id of the server used for the operation."
---

<pre><code>uint32_t
mongoc_cursor_get_server_id (const mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the opaque id of the server used for the operation.</p>
<p>This number is zero until the driver actually uses a server when executing the find operation or mongoc_cursor_set_server_id() is called.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
