---
title: "bson_vector_packed_bit_const_view_length(3)"
name: "bson_vector_packed_bit_const_view_length"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_length/"
description: "Return the number of elements in a Vector referenced by a bson_vector_packed_bit_const_view_t."
---

<p>Return the number of elements in a Vector referenced by a bson_vector_packed_bit_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>size_t
bson_vector_packed_bit_const_view_length (bson_vector_packed_bit_const_view_t view);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>view</b>: A valid bson_vector_packed_bit_const_view_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>An element count is calculated from information stored inside the <i>bson_vector_packed_bit_const_view_t</i> value.</p> <h2>RETURNS</h2>
<p>The number of elements, as a <b>size_t</b>.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_length()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
