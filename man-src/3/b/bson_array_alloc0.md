---
title: "bson_array_alloc0(3)"
name: "bson_array_alloc0"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_array_alloc0/"
description: "bson_array_alloc0 – This is a portable calloc() wrapper to allocate an array of objects that also sets the memory to zero."
---

<pre><code>#define BSON_ARRAY_ALLOC0(Count, Type) \
   (Type*) bson_array_alloc0 (Count, sizeof (Type))
void *
bson_array_alloc0 (size_t num_elems, size_t elem_size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>num_elems</b>: A size_t containing the number of objects to allocate.</li> <li><b>elem_size</b>: A size_t containing the size of each object in bytes.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a portable <b>calloc()</b> wrapper to allocate an array of objects that also sets the memory to zero.</p>
<p>If <b>num_elems * elem_size</b> cannot be represented in a size_t or there was a failure to allocate <b>num_elems * elem_size</b> bytes, the process will be aborted.</p>
<p><b>Warning:</b></p> <p>This function will abort on failure to allocate memory.</p><h2>RETURNS</h2>
<p>A pointer to a memory region which <i>HAS</i> been zeroed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
