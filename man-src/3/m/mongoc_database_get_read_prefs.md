---
title: "mongoc_database_get_read_prefs(3)"
name: "mongoc_database_get_read_prefs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_get_read_prefs/"
description: "mongoc_database_get_read_prefs – Fetches the default read preferences to use with database."
---

<pre><code>const mongoc_read_prefs_t *
mongoc_database_get_read_prefs (const mongoc_database_t *database);</code></pre><p>Fetches the default read preferences to use with database.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>database</b>: A mongoc_database_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_write_concern_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
