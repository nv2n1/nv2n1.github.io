---
title: "bson_vector_float32_view_write(3)"
name: "bson_vector_float32_view_write"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_float32_view_write/"
description: "Copy a contiguous block of elements from a C float array into a bson_vector_float32_view_t."
---

<p>Copy a contiguous block of elements from a C <b>float</b> array into a bson_vector_float32_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_float32_view_write (bson_vector_float32_view_t view,
                                const float *values,
                                size_t element_count,
                                size_t vector_offset_elements)</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view</b>: A valid bson_vector_float32_view_t.</li> <li><b>values</b>: Location where the <b>float</b> elements will be copied from.</li> <li><b>element_count</b>: Number of elements to write.</li> <li><b>vector_offset_elements</b>: The vector index of the first element to write.</li>
</ul><h2>DESCRIPTION</h2>
<p>Elements are copied in bulk from the provided pointer into the view.</p> <h2>RETURNS</h2>
<p>If the <b>element_count</b> and <b>vector_offset_elements</b> parameters overflow the bounds of the Vector, returns false without taking any other action. If the parameters are in range, this is guaranteed to succeed. On success, returns true and writes to <b>element_count</b> elements in the Vector starting at <b>vector_offset_elements</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
