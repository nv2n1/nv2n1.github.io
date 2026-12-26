---
title: "mongoc_cursor_clone(3)"
name: "mongoc_cursor_clone"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_clone/"
description: "mongoc_cursor_clone – This function shall create a copy of a mongoc_cursor_t."
---

<pre><code>mongoc_cursor_t *
mongoc_cursor_clone (const mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall create a copy of a mongoc_cursor_t. The cloned cursor will be reset to the beginning of the query, and therefore the query will be re-executed on the MongoDB server when mongoc_cursor_next() is called.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_cursor_t that should be freed with mongoc_cursor_destroy() when no longer in use.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
