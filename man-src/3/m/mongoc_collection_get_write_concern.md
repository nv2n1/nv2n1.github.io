---
title: "mongoc_collection_get_write_concern(3)"
name: "mongoc_collection_get_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_get_write_concern/"
description: "mongoc_collection_get_write_concern – Fetches the default write concern to be used on write operations originating from collection and not specifying a write concern."
---

<pre><code>const mongoc_write_concern_t *
mongoc_collection_get_write_concern (const mongoc_collection_t *collection);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>collection</b>: A mongoc_collection_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the default write concern to be used on write operations originating from <b>collection</b> and not specifying a write concern.</p> <h2>RETURNS</h2>
<p>A mongoc_write_concern_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
