---
title: "bson_vector_packed_bit_const_view_init(3)"
name: "bson_vector_packed_bit_const_view_init"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_init/"
description: "Initialize a bson_vector_packed_bit_const_view_t from a const uint8_t buffer."
---

<p>Initialize a bson_vector_packed_bit_const_view_t from a const <b>uint8_t</b> buffer.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_packed_bit_const_view_init (bson_vector_packed_bit_const_view_t *view_out,
                                        const uint8_t *binary_data,
                                        uint32_t binary_data_len);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view_out</b>: A bson_vector_packed_bit_const_view_t is written here on success.</li> <li><b>binary_data</b>: A pointer to the BSON Binary data block to be validated.</li> <li><b>binary_data_len</b>: Length of the binary data block, in bytes.</li>
</ul><h2>DESCRIPTION</h2>
<p>The length, header, and trailing padding of the provided binary data block will be checked for a valid Vector of <b>packed_bit</b> element type. On success, the pointer and length are packaged as a bson_vector_packed_bit_const_view_t written to <b>*view_out</b>. The view will only be valid as long as <b>binary_data</b> is valid.</p> <h2>RETURNS</h2>
<p>Returns true if the view was successfully initialized.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_init()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
