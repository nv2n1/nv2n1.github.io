---
title: "bson_vector_packed_bit_binary_data_length(3)"
name: "bson_vector_packed_bit_binary_data_length"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_binary_data_length/"
description: "Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of packed_bit elements."
---

<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>packed_bit</b> elements.</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t
bson_vector_packed_bit_binary_data_length (size_t element_count);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of single-bit elements, as a <b>size_t</b>.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h2>RETURNS</h2>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
