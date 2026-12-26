---
title: "mongoc_database_get_write_concern(3)"
name: "mongoc_database_get_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_get_write_concern/"
description: "mongoc_database_get_write_concern – This function retrieves the default mongoc_write_concern_t to use with database as configured by the client."
---

<pre><code>const mongoc_write_concern_t *
mongoc_database_get_write_concern (const mongoc_database_t *database);</code></pre><p>This function retrieves the default mongoc_write_concern_t to use with database as configured by the client.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>database</b>: A mongoc_database_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_write_concern_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
