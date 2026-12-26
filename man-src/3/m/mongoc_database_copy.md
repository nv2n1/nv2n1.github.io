---
title: "mongoc_database_copy(3)"
name: "mongoc_database_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_copy/"
description: "mongoc_database_copy – Performs a deep copy of the database struct and its configuration."
---

<pre><code>mongoc_database_t *
mongoc_database_copy (mongoc_database_t *database);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>database</b>: A mongoc_database_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a deep copy of the <b>database</b> struct and its configuration. Useful if you intend to call mongoc_database_set_write_concern(), mongoc_database_set_read_prefs(), or mongoc_database_set_read_concern(), and want to preserve an unaltered copy of the struct.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_database_t that should be freed with mongoc_database_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
