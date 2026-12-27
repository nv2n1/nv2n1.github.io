---
title: "bson_vector_float32_const_view_read(3)"
name: "bson_vector_float32_const_view_read"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_float32_const_view_read/"
description: "Copy a contiguous block of elements from a bson_vector_float32_const_view_t into a C array of float."
---

<p>Copy a contiguous block of elements from a bson_vector_float32_const_view_t into a C array of <b>float</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_float32_const_view_read (bson_vector_float32_const_view_t view,
                                     float *values_out,
                                     size_t element_count,
                                     size_t vector_offset_elements);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view</b>: A valid bson_vector_float32_const_view_t.</li> <li><b>values_out</b>: Location where the <b>float</b> elements will be read to.</li> <li><b>element_count</b>: Number of elements to read.</li> <li><b>vector_offset_elements</b>: The vector index of the first element to read.</li>
</ul><h2>DESCRIPTION</h2>
<p>Elements are copied in bulk from the view to the provided output pointer.</p> <h2>RETURNS</h2>
<p>If the <b>element_count</b> and <b>vector_offset_elements</b> parameters overflow the bounds of the Vector, returns false without taking any other action. If the parameters are in range, this is guaranteed to succeed. On success, returns true and reads <b>element_count</b> elements into <b>*values_out</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_float32_view_read()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
