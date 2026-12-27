---
title: "mongoc_cursor_set_server_id(3)"
name: "mongoc_cursor_set_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_set_server_id/"
description: "mongoc_cursor_set_server_id – Specifies which server to use for the operation."
---

<pre><code>bool
mongoc_cursor_set_server_id (mongoc_cursor_t *cursor, uint32_t server_id)</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>server_id</b>: An opaque id identifying the server to use.</li>
</ul><h2>DESCRIPTION</h2>
<p>Specifies which server to use for the operation. This function has an effect only if called before the find operation is executed.</p>
<p>Use <b>mongoc_cursor_set_server_id</b> only for building a language driver that wraps the C Driver. When writing applications in C, leave the server id unset and allow the driver to choose a suitable server from the find operation's read preference.</p> <h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and logs an error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
