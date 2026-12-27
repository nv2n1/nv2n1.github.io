---
title: "mongoc_bulk_operation_get_let(3)"
name: "mongoc_bulk_operation_get_let"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_let/"
description: "mongoc_bulk_operation_get_let – Retrieves a BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language."
---

<pre><code>const bson_t*
mongoc_bulk_operation_get_let (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves a BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</p>
<p>These constants can be accessed by all update, replace, and delete operations executed as part of this bulk.</p> <h2>RETURNS</h2>
<p>A bson_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
