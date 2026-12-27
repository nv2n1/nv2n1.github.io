---
title: "bson_vector_int8_const_view_pointer(3)"
name: "bson_vector_int8_const_view_pointer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_int8_const_view_pointer/"
description: "Obtain a direct int8_t pointer to the Vector elements referenced by a bson_vector_int8_const_view_t."
---

<p>Obtain a direct <b>int8_t</b> pointer to the Vector elements referenced by a bson_vector_int8_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>const int8_t *
bson_vector_int8_const_view_pointer (bson_vector_int8_const_view_t view);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>view</b>: A valid bson_vector_int8_const_view_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Unwraps a vector view into a bare pointer. The <b>int8</b> Vector elements use a serialized format that's fully compatible with a C <b>int8_t</b>.</p> <h2>RETURNS</h2>
<p>A pointer derived from the pointer this View was created from. Its lifetime matches that of the original pointer. If the view was created from a bson_iter_t, it will be valid until the underlying bson_t is otherwise modified or destroyed.</p>
<p><b>See also:</b></p> <pre>bson_vector_int8_view_pointer()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
