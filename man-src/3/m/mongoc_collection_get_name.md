---
title: "mongoc_collection_get_name(3)"
name: "mongoc_collection_get_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_get_name/"
description: "mongoc_collection_get_name – Fetches the name of collection."
---

<pre><code>const char *
mongoc_collection_get_name (mongoc_collection_t *collection);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>collection</b>: A mongoc_collection_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the name of <b>collection</b>.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
