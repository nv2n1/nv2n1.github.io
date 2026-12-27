---
title: "mongoc_bulk_operation_get_collection(3)"
name: "mongoc_bulk_operation_get_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_collection/"
description: "mongoc_bulk_operation_get_collection – Retrieves the collection name."
---

<pre><code>const char*
mongoc_bulk_operation_get_collection (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the collection name.</p> <h2>RETURNS</h2>
<p>A C string that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
