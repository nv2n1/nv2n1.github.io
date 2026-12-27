---
title: "mongoc_bulk_operation_set_let(3)"
name: "mongoc_bulk_operation_set_let"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_set_let/"
description: "mongoc_bulk_operation_set_let – Defines constants that can be accessed by all update, replace, and delete operations executed as part of this bulk."
---

<pre><code>void
mongoc_bulk_operation_set_let (
   mongoc_bulk_operation_t *bulk, const bson_t *let);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>let</b>: A BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</li>
</ul><h2>DESCRIPTION</h2>
<p>Defines constants that can be accessed by all update, replace, and delete operations executed as part of this bulk.</p>
<p>It is prohibited to call this function after adding operations to the bulk.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
