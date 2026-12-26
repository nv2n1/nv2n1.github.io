---
title: "mongoc_collection_copy(3)"
name: "mongoc_collection_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_copy/"
description: "mongoc_collection_copy – Performs a deep copy of the collection struct and its configuration."
---

<pre><code>mongoc_collection_t *
mongoc_collection_copy (mongoc_collection_t *collection);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>collection</b>: A mongoc_collection_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a deep copy of the <b>collection</b> struct and its configuration. Useful if you intend to call mongoc_collection_set_write_concern(), mongoc_collection_set_read_prefs(), or mongoc_collection_set_read_concern(), and want to preserve an unaltered copy of the struct.</p>
<p>This function does <i>not</i> copy the contents of the collection on the MongoDB server.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_collection_t that should be freed with mongoc_collection_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
