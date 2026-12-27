---
title: "bson_iter_offset(3)"
name: "bson_iter_offset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_offset/"
description: "bson_iter_offset – Fetches the offset for the current element observed by iter."
---

<pre><code>uint32_t
bson_iter_offset (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the offset for the current element observed by <b>iter</b>.</p> <h2>RETURNS</h2>
<p>An unsigned integer representing the offset in the BSON data of the current element.</p>
<p><b>See also:</b></p> <pre>bson_iter_init_from_data_at_offset() to use this offset to reconstruct a bson_iter_t in constant time.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
