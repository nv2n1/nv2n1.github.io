---
title: "bson_vector_int8_view_t(3)"
name: "bson_vector_int8_view_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_int8_view_t/"
description: "A reference to mutable non-owned BSON Binary data holding a valid Vector of int8 element type."
---

<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_view_t;</code></pre><h2>DESCRIPTION</h2>
<p>bson_vector_int8_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h2>EXAMPLE</h2> 
<pre>static const int8_t values[] = {1, 2, 3};
const size_t values_count = sizeof values / sizeof values[0];
bson_vector_int8_view_t view;
BSON_ASSERT (BSON_APPEND_VECTOR_INT8_UNINIT (&amp;doc, &quot;vector&quot;, values_count, &amp;view));
BSON_ASSERT (bson_vector_int8_view_write (view, values, values_count, 0));
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_int8_uninit()
bson_vector_int8_const_view_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
