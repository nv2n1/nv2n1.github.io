---
title: "mongoc_cursor_get_limit(3)"
name: "mongoc_cursor_get_limit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_get_limit/"
description: "mongoc_cursor_get_limit – Return the value set with mongoc_cursor_set_limit() or mongoc_collection_find_with_opts()."
---

<pre><code>int64_t
mongoc_cursor_get_limit (mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the value set with mongoc_cursor_set_limit() or mongoc_collection_find_with_opts().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
