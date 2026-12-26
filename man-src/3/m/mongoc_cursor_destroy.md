---
title: "mongoc_cursor_destroy(3)"
name: "mongoc_cursor_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_destroy/"
description: "mongoc_cursor_destroy – Frees a mongoc_cursor_t and releases all associated resources."
---

<pre><code>void
mongoc_cursor_destroy (mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees a mongoc_cursor_t and releases all associated resources. If a server-side cursor has been allocated, it will be released as well. Does nothing if <b>cursor</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
