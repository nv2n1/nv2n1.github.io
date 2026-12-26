---

title: "bson_copy(3)"
name: "bson_copy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_copy/"
description: "bson_copy – The bson_copy() function shall copy the contents of a bson document into a new bson_t."
---

<pre><code>bson_t *
bson_copy (const bson_t *bson);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bson</b>: A bson_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_copy() function shall copy the contents of a bson document into a new bson_t.</p>
<p>The resulting bson_t should be freed with bson_destroy().</p> <h2>RETURNS</h2>
<p>A newly allocated bson_t that should be freed with bson_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
