---
title: "mongoc_cursor_get_host(3)"
name: "mongoc_cursor_get_host"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_get_host/"
description: "mongoc_cursor_get_host – Fetches the MongoDB host that the cursor is communicating with in the host out parameter."
---

<pre><code>void
mongoc_cursor_get_host (mongoc_cursor_t *cursor, mongoc_host_list_t *host);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>host</b>: A mongoc_host_list_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Fetches the MongoDB host that the cursor is communicating with in the <b>host</b> out parameter.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
