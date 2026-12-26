---

title: "bson_sized_new(3)"
name: "bson_sized_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_sized_new/"
description: "bson_sized_new – The bson_sized_new() function shall create a new bson_t on the heap with a preallocated buffer."
---

<pre><code>bson_t *
bson_sized_new (size_t size);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>size</b>: The size to pre-allocate for the underlying buffer.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_sized_new() function shall create a new bson_t on the heap with a preallocated buffer. This is useful if you have a good idea of the size of the resulting document.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_t that should be freed with bson_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
