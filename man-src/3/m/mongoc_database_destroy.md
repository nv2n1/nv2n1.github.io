---
title: "mongoc_database_destroy(3)"
name: "mongoc_database_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_destroy/"
description: "mongoc_database_destroy – Releases all resources associated with database, including freeing the structure."
---

<pre><code>void
mongoc_database_destroy (mongoc_database_t *database);</code></pre><p>Releases all resources associated with database, including freeing the structure. Does nothing if database is NULL.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>database</b>: A mongoc_database_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
