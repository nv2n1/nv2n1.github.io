---
title: "bson_vector_packed_bit_const_view_length_bytes(3)"
name: "bson_vector_packed_bit_const_view_length_bytes"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_length_bytes/"
description: "Return the number of packed bytes in a Vector referenced by a bson_vector_packed_bit_const_view_t."
---

<p>Return the number of packed bytes in a Vector referenced by a bson_vector_packed_bit_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>size_t
bson_vector_packed_bit_const_view_length_bytes (bson_vector_packed_bit_const_view_t view);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>view</b>: A valid bson_vector_packed_bit_const_view_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>A byte count is calculated from the view's stored binary block length. If the element count isn't a multiple of 8, the final byte will include bits that do not belong to any element.</p> <h2>RETURNS</h2>
<p>The number of bytes, as a <b>size_t</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_length_bytes()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
