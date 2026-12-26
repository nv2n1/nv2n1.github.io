---
title: "mongoc_collection_destroy(3)"
name: "mongoc_collection_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_destroy/"
description: "mongoc_collection_destroy – This function shall destroy a mongoc_collection_t and its associated resources."
---

<pre><code>void
mongoc_collection_destroy (mongoc_collection_t *collection);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>collection</b>: A mongoc_collection_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall destroy a mongoc_collection_t and its associated resources. Does nothing if <b>collection</b> is NULL.</p>
<p><b>Warning:</b></p> <p>Always destroy a mongoc_cursor_t created from a collection before destroying the collection.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
