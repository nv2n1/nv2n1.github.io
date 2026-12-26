---
title: "mongoc_cursor_current(3)"
name: "mongoc_cursor_current"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_current/"
description: "mongoc_cursor_current – Fetches the cursors current document or NULL if there has been an error."
---

<pre><code>const bson_t *
mongoc_cursor_current (const mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the cursors current document or <b>NULL</b> if there has been an error.</p> <h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed or <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
