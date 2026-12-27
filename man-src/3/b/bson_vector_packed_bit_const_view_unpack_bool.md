---
title: "bson_vector_packed_bit_const_view_unpack_bool(3)"
name: "bson_vector_packed_bit_const_view_unpack_bool"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_unpack_bool/"
description: "Unpack a contiguous block of elements from a bson_vector_packed_bit_const_view_t into a C array of bool."
---

<p>Unpack a contiguous block of elements from a bson_vector_packed_bit_const_view_t into a C array of <b>bool</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_packed_bit_const_view_unpack_bool (bson_vector_packed_bit_const_view_t view,
                                               bool *unpacked_values_out,
                                               size_t element_count,
                                               size_t vector_offset_elements);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view</b>: A valid bson_vector_packed_bit_const_view_t.</li> <li><b>unpacked_values_out</b>: Location where the <b>bool</b> elements will be unpacked to.</li> <li><b>element_count</b>: Number of elements to unpack.</li> <li><b>vector_offset_elements</b>: The vector index of the first element to unpack.</li>
</ul><h2>DESCRIPTION</h2>
<p>Elements are unpacked from individual bits into a C array of <b>bool</b>.</p> <h2>RETURNS</h2>
<p>If the <b>element_count</b> and <b>vector_offset_elements</b> parameters overflow the bounds of the Vector, returns false without taking any other action. If the parameters are in range, this is guaranteed to succeed. On success, returns true and unpacks <b>element_count</b> elements into <b>*unpacked_values_out</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_unpack_bool()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
