---
title: "bson_vector_int8_const_view_t(3)"
name: "bson_vector_int8_const_view_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_int8_const_view_t/"
description: "A reference to non-owned const BSON Binary data holding a valid Vector of int8 element type."
---

<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_const_view_t;</code></pre><h2>DESCRIPTION</h2>
<p>bson_vector_int8_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h2>EXAMPLE</h2> 
<pre>bson_iter_t iter;
bson_vector_int8_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_int8_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_int8_const_view_length (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    int8_t element;
    BSON_ASSERT (bson_vector_int8_const_view_read (view, &amp;element, 1, i));
    printf (&quot; [%d] = %d\n&quot;, (int) i, (int) element);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_int8_view_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
