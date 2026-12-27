---
title: "mongoc_bulk_operation_get_database(3)"
name: "mongoc_bulk_operation_get_database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_database/"
description: "mongoc_bulk_operation_get_database – Retrieves the database name."
---

<pre><code>const char*
mongoc_bulk_operation_get_database (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the database name.</p> <h2>RETURNS</h2>
<p>A C string that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
