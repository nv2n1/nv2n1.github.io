---
title: "bson_vector_packed_bit_view_write_packed(3)"
name: "bson_vector_packed_bit_view_write_packed"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_view_write_packed/"
description: "Copy a contiguous block of packed bytes into a bson_vector_packed_bit_view_t."
---

<p>Copy a contiguous block of packed bytes into a bson_vector_packed_bit_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_packed_bit_view_write_packed (bson_vector_packed_bit_view_t view,
                                          const uint8_t *packed_values,
                                          size_t byte_count,
                                          size_t vector_offset_bytes);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view</b>: A valid bson_vector_packed_bit_view_t.</li> <li><b>packed_values</b>: Location where the packed bytes will be copied from.</li> <li><b>byte_count</b>: Number of bytes to write.</li> <li><b>vector_offset_bytes</b>: The byte index of the first packed byte to write.</li>
</ul><h2>DESCRIPTION</h2>
<p>Packed bytes are copied in bulk from the input pointer to the provided view.</p>
<p>If the Vector's element count isn't a multiple of 8, its final byte will include bits that do not belong to any element. This function cannot be used to modify the unused bits, they will be explicitly zeroed if set.</p> <h2>RETURNS</h2>
<p>If the <b>byte_count</b> and <b>vector_offset_bytes</b> parameters overflow the bounds of the Vector, returns false without taking any other action. If the parameters are in range, this is guaranteed to succeed. On success, returns true and writes <b>byte_count</b> bytes from <b>*packed_values</b> into the Vector starting at byte index <b>vector_offset_bytes</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_read_packed()
bson_vector_packed_bit_const_view_read_packed()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
