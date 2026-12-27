---
title: "bson_vector_packed_bit_view_t(3)"
name: "bson_vector_packed_bit_view_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_view_t/"
description: "A reference to mutable non-owned BSON Binary data holding a valid Vector of packed_bit element type."
---

<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>packed_bit</b> element type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_packed_bit_view_t {
   /*&lt; private &gt;*/
} bson_vector_packed_bit_view_t;</code></pre><h2>DESCRIPTION</h2>
<p>bson_vector_packed_bit_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as a <b>packed_bit</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h2>EXAMPLE</h2> 
<pre>// Fill a new vector with individual boolean elements
{
    static const bool bool_values[] = {true, false, true, true, false};
    const size_t bool_values_count = sizeof bool_values / sizeof bool_values[0];
    bson_vector_packed_bit_view_t view;
    BSON_ASSERT (BSON_APPEND_VECTOR_PACKED_BIT_UNINIT (&amp;doc, &quot;from_bool&quot;, bool_values_count, &amp;view));
    BSON_ASSERT (bson_vector_packed_bit_view_pack_bool (view, bool_values, bool_values_count, 0));
}
// Fill another new vector with packed bytes
{
    static const uint8_t packed_bytes[] = {0xb0};
    const size_t unused_bits_count = 3;
    const size_t packed_values_count = sizeof packed_bytes * 8 - unused_bits_count;
    bson_vector_packed_bit_view_t view;
    BSON_ASSERT (BSON_APPEND_VECTOR_PACKED_BIT_UNINIT (&amp;doc, &quot;from_packed&quot;, packed_values_count, &amp;view));
    BSON_ASSERT (bson_vector_packed_bit_view_write_packed (view, packed_bytes, sizeof packed_bytes, 0));
}
// Compare both vectors. They match exactly.
{
    bson_iter_t from_bool_iter, from_packed_iter;
    BSON_ASSERT (bson_iter_init_find (&amp;from_bool_iter, &amp;doc, &quot;from_bool&quot;));
    BSON_ASSERT (bson_iter_init_find (&amp;from_packed_iter, &amp;doc, &quot;from_packed&quot;));
    BSON_ASSERT (bson_iter_binary_equal (&amp;from_bool_iter, &amp;from_packed_iter));
}
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_packed_bit_uninit()
bson_vector_packed_bit_const_view_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
