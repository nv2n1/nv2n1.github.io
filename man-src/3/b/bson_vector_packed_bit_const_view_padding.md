---
title: "bson_vector_packed_bit_const_view_padding(3)"
name: "bson_vector_packed_bit_const_view_padding"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_padding/"
description: "Returns the number of unused bits in a Vector referenced by a bson_vector_packed_bit_const_view_t."
---

<p>Returns the number of unused bits in a Vector referenced by a bson_vector_packed_bit_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>size_t
bson_vector_packed_bit_const_view_padding (bson_vector_packed_bit_const_view_t view);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>view</b>: A valid bson_vector_packed_bit_const_view_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The 3-bit <b>padding</b> field is extracted from a copy of the Vector header inside <b>view</b>.</p> <h2>RETURNS</h2>
<p>The number of unused bits in the final packed byte. Guaranteed to be between 0 and 7 inclusive. Vector validation guarantees that empty Vectors have a <b>padding</b> of 0.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_padding()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
