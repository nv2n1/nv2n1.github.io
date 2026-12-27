---
title: "bson_vector_packed_bit_const_view_read_packed(3)"
name: "bson_vector_packed_bit_const_view_read_packed"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_read_packed/"
description: "Copy a contiguous block of packed bytes out of a bson_vector_packed_bit_const_view_t."
---

<p>Copy a contiguous block of packed bytes out of a bson_vector_packed_bit_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_packed_bit_const_view_read_packed (bson_vector_packed_bit_const_view_t view,
                                               uint8_t *packed_values_out,
                                               size_t byte_count,
                                               size_t vector_offset_bytes);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view</b>: A valid bson_vector_packed_bit_const_view_t.</li> <li><b>packed_values_out</b>: Location where the packed bytes will be read to.</li> <li><b>byte_count</b>: Number of bytes to read.</li> <li><b>vector_offset_bytes</b>: The byte index of the first packed byte to read.</li>
</ul><h2>DESCRIPTION</h2>
<p>Packed bytes are copied in bulk from the view to the provided output pointer.</p>
<p>If the Vector's element count isn't a multiple of 8, its final byte will include bits that do not belong to any element. Vector validation checks that these bits are zero.</p> <h2>RETURNS</h2>
<p>If the <b>byte_count</b> and <b>vector_offset_bytes</b> parameters overflow the bounds of the Vector, returns false without taking any other action. If the parameters are in range, this is guaranteed to succeed. On success, returns true and reads <b>byte_count</b> bytes into <b>*packed_values_out</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_read_packed()
bson_vector_packed_bit_view_write_packed()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
