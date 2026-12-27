---
title: "libbson_binary_vector(3)"
name: "libbson_binary_vector"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libbson_binary_vector/"
description: "In Libbson, we use the term Vector to refer to a data representation for compact storage of uniform elements, defined by the BSON Binary Subtype 9 – Vector <https://github.com/mongodb/specifications/blob/master/source/bson-binary-vector/bson-binary-vector.md> specification."
---

<p>In Libbson, we use the term <i>Vector</i> to refer to a data representation for compact storage of uniform elements, defined by the BSON Binary Subtype 9 - Vector &lt;https://github.com/mongodb/specifications/blob/master/source/bson-binary-vector/bson-binary-vector.md&gt; specification.</p>
<p>Libbson includes API support for Vectors:</p> <ul> <li>The <i>view</i> APIs provide an efficient way to access elements of Vector fields that reside within bson_t storage.</li> <li>Integration between <i>views</i> and other Libbson features: append, array builder, iter.</li> <li>Vectors can be converted to and from a plain BSON Array, subject to the specification's type conversion rules.</li>
</ul><p>The specification currently defines three element types, which Libbson interprets as:</p> <ul> <li><b>int8</b>: signed integer elements, equivalent to C <b>int8_t</b>.</li> <li><b>float32</b>: IEEE 754 floating point, 32 bits per element, least-significant byte first. After alignment and byte swapping, elements are equivalent to C <b>float</b>.</li> <li><b>packed_bit</b>: single-bit integer elements, packed most-significant bit first. Accessible in packed form as C <b>uint8_t</b> or as unpacked elements using C <b>bool</b>.</li>
</ul><h2>VECTOR VIEWS</h2> <h3>bson_vector_int8_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_int8_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>static const int8_t values[] = {1, 2, 3};
const size_t values_count = sizeof values / sizeof values[0];
bson_vector_int8_view_t view;
BSON_ASSERT (BSON_APPEND_VECTOR_INT8_UNINIT (&amp;doc, &quot;vector&quot;, values_count, &amp;view));
BSON_ASSERT (bson_vector_int8_view_write (view, values, values_count, 0));
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_int8_uninit()
bson_vector_int8_const_view_t</pre>

<h3>bson_vector_int8_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>int8</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_int8_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_int8_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_int8_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as an <b>int8</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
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

<h3>bson_vector_float32_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>float32</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_float32_view_t {
   /*&lt; private &gt;*/
} bson_vector_float32_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_float32_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as a <b>float32</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>static const float values[] = {1.0f, 2.0f, 3.0f};
const size_t values_count = sizeof values / sizeof values[0];
bson_vector_float32_view_t view;
BSON_ASSERT (BSON_APPEND_VECTOR_FLOAT32_UNINIT (&amp;doc, &quot;vector&quot;, values_count, &amp;view));
BSON_ASSERT (bson_vector_float32_view_write (view, values, values_count, 0));
</pre>
<p><b>See also:</b></p> <pre>bson_append_vector_float32_uninit()
bson_vector_float32_const_view_t</pre>

<h3>bson_vector_float32_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>float32</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_float32_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_float32_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_float32_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as a <b>float32</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
bson_vector_float32_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_float32_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_float32_const_view_length (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    float element;
    BSON_ASSERT (bson_vector_float32_const_view_read (view, &amp;element, 1, i));
    printf (&quot; [%d] = %f\n&quot;, (int) i, element);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_float32_view_t</pre>

<h3>bson_vector_packed_bit_view_t</h3>
<p>A reference to mutable non-owned BSON Binary data holding a valid Vector of <b>packed_bit</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_packed_bit_view_t {
   /*&lt; private &gt;*/
} bson_vector_packed_bit_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_packed_bit_view_t is a structure that acts as an opaque reference to a block of memory that has been validated as a <b>packed_bit</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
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

<h3>bson_vector_packed_bit_const_view_t</h3>
<p>A reference to non-owned const BSON Binary data holding a valid Vector of <b>packed_bit</b> element type.</p> <h3>Synopsis</h3> 
<pre>#include &lt;bson/bson.h&gt;
typedef struct bson_vector_packed_bit_const_view_t {
   /*&lt; private &gt;*/
} bson_vector_packed_bit_const_view_t;
</pre>
<h3>Description</h3>
<p>bson_vector_packed_bit_const_view_t is a structure that acts as an opaque const reference to a block of memory that has been validated as a <b>packed_bit</b> vector.</p>
<p>It is meant to be passed by value and can be discarded at any time. The contents of the structure should be considered private.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the view and it is an error to modify the bson_t while using the view.</p> <h3>Example</h3> 
<pre>bson_iter_t iter;
bson_vector_packed_bit_const_view_t view;
if (bson_iter_init_find (&amp;iter, &amp;doc, &quot;vector&quot;) &amp;&amp; bson_vector_packed_bit_const_view_from_iter (&amp;view, &amp;iter)) {
  size_t length = bson_vector_packed_bit_const_view_length (view);
  size_t length_bytes = bson_vector_packed_bit_const_view_length_bytes (view);
  size_t padding = bson_vector_packed_bit_const_view_padding (view);
  printf (&quot;Elements in 'vector':\n&quot;);
  for (size_t i = 0; i &lt; length; i++) {
    bool element;
    BSON_ASSERT (bson_vector_packed_bit_const_view_unpack_bool (view, &amp;element, 1, i));
    printf (&quot; elements[%d] = %d\n&quot;, (int) i, (int) element);
  }
  printf (&quot;Bytes in 'vector': (%d bits unused)\n&quot;, (int) padding);
  for (size_t i = 0; i &lt; length_bytes; i++) {
    uint8_t packed_byte;
    BSON_ASSERT (bson_vector_packed_bit_const_view_read_packed (view, &amp;packed_byte, 1, i));
    printf (&quot; bytes[%d] = 0x%02x\n&quot;, (int) i, (unsigned) packed_byte);
  }
}
</pre>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_t</pre>

<h2>INTEGRATION</h2> <dl> 
<dt>•</dt> 
<dd>Allocating Vectors inside bson_t:</dd>
</dl> <h3>bson_append_vector_int8_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_INT8_UNINIT(b, key, count, view) \
   bson_append_vector_int8_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_int8_uninit (bson_t *bson,
                                const char *key,
                                int key_length,
                                size_t element_count,
                                bson_vector_int8_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_int8_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>int8</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h3>bson_append_vector_float32_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_FLOAT32_UNINIT(b, key, count, view) \
   bson_append_vector_float32_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_float32_uninit (bson_t *bson,
                                   const char *key,
                                   int key_length,
                                   size_t element_count,
                                   bson_vector_float32_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_float32_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>float32</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h3>bson_append_vector_packed_bit_uninit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_PACKED_BIT_UNINIT(b, key, count, view) \
   bson_append_vector_packed_bit_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_packed_bit_uninit (bson_t *bson,
                                      const char *key,
                                      int key_length,
                                      size_t element_count,
                                      bson_vector_packed_bit_view_t *view_out);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_packed_bit_view_t with uninitialized elements.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>packed_bit</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<dl> 
<dt>•</dt> 
<dd>Accessing an existing Vector via bson_iter_t:</dd>
</dl> 
<pre>#define BSON_ITER_HOLDS_VECTOR(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_INT8(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_FLOAT32(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_PACKED_BIT(iter) /* ... */
</pre>
<h2>ARRAY CONVERSION</h2> <dl> 
<dt>•</dt> 
<dd>Polymorphic array-from-vector:</dd>
</dl> <h3>bson_append_array_from_vector()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR(b, key, iter) \
   bson_append_array_from_vector (b, key, (int) strlen (key), iter)
bool
bson_append_array_from_vector (bson_t *bson,
                               const char *key,
                               int key_length,
                               const bson_iter_t *iter);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>iter</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Type specific array-from-vector:</dd>
</dl> <h3>bson_append_array_from_vector_int8()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_INT8(b, key, view) \
   bson_append_array_from_vector_int8 (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_int8 (bson_t *bson,
                                    const char *key,
                                    int key_length,
                                    bson_vector_int8_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_int8_const_view_t pointing to validated <b>int8</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_int8_elements()</pre>

<h3>bson_append_array_from_vector_float32()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_FLOAT32(b, key, view) \
   bson_append_array_from_vector_float32 (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_float32 (bson_t *bson,
                                       const char *key,
                                       int key_length,
                                       bson_vector_float32_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_float32_const_view_t pointing to validated <b>float32</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_float32_elements()</pre>

<h3>bson_append_array_from_vector_packed_bit()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_ARRAY_FROM_VECTOR_PACKED_BIT(b, key, view) \
   bson_append_array_from_vector_packed_bit (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_packed_bit (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          bson_vector_packed_bit_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_packed_bit_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Using bson_array_builder_t for array-from-vector:</dd>
</dl> <h3>bson_array_builder_append_vector_int8_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_int8_elements (bson_array_builder_t *builder,
                                                bson_vector_int8_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_int8_const_view_t pointing to validated <b>int8</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be losslessly extended from <b>int8_t</b> to <b>int32_t</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_float32_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_float32_elements (bson_array_builder_t *builder,
                                                   bson_vector_float32_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_float32_const_view_t pointing to validated <b>float32</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be converted from <b>float</b> to <b>double</b> precision.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_packed_bit_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_packed_bit_elements (bson_array_builder_t *builder,
                                                      bson_vector_packed_bit_const_view_t view);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be <b>0</b> or <b>1</b> written as a <b>BSON_TYPE_INT32</b>.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h3>bson_array_builder_append_vector_elements()</h3> <h3>Synopsis</h3> 
<pre>bool
bson_array_builder_append_vector_elements (bson_array_builder_t *builder,
                                           const bson_iter_t *iter);
</pre>
<h3>Parameters</h3> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h3>Description</h3>
<p>Converts the Vector pointed to by <b>iter</b> into elements of a plain BSON Array, written to <b>builder</b>. This conversion is polymorphic: A converted element type will be chosen based on the type of the input Vector. For details, see the type-specific versions of this function.</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_int8_elements()
bson_array_builder_append_vector_float32_elements()
bson_array_builder_append_vector_packed_bit_elements()</pre>

<dl> 
<dt>•</dt> 
<dd>Type specific vector-from-array:</dd>
</dl> <h3>bson_append_vector_int8_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_INT8_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_int8_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_int8_from_array (bson_t *bson,
                                    const char *key,
                                    int key_length,
                                    const bson_iter_t *iter,
                                    bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>int8</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be an integer (<b>BSON_TYPE_INT32</b> or <b>BSON_TYPE_INT64</b>) in the range <b>INT8_MIN</b> (-128) through <b>INT8_MAX</b> (127) inclusive. If any element has an incorrect type or an out-of-range value, the conversion fails with an <b>error</b> message providing details, and no changes are made to <b>bson</b>.</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t.</p> <h3>bson_append_vector_float32_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_FLOAT32_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_float32_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_float32_from_array (bson_t *bson,
                                       const char *key,
                                       int key_length,
                                       const bson_iter_t *iter,
                                       bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>float32</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be double-precision floating point number. (<b>BSON_TYPE_DOUBLE</b>)</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t.</p> <h3>bson_append_vector_packed_bit_from_array()</h3> <h3>Synopsis</h3> 
<pre>#define BSON_APPEND_VECTOR_PACKED_BIT_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_packed_bit_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_packed_bit_from_array (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          const bson_iter_t *iter,
                                          bson_error_t *error);
</pre>
<h3>Parameters</h3> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h3>Description</h3>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>packed_bit</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be either an integer (<b>BSON_TYPE_INT32</b> or <b>BSON_TYPE_INT64</b>) with the values <b>0</b> or <b>1</b>, or boolean (<b>BSON_TYPE_BOOL</b>). If any element has an incorrect type or an out-of-range value, the conversion fails with an <b>error</b> message providing details, and no changes are made to <b>bson</b>.</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h3>Returns</h3>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t. <br/> <br/>
</p> <h2>ADDITIONAL DEFINITIONS</h2> <dl> 
<dt>•</dt> 
<dd>Binary subtype:</dd>
</dl> 
<pre>typedef enum {
  BSON_SUBTYPE_VECTOR = 0x09,
  /* ... */
} bson_subtype_t;
</pre>
<dl> 
<dt>•</dt> 
<dd>Byte length of the Vector header:</dd>
</dl> 
<pre>// Length of the required header for BSON_SUBTYPE_VECTOR, in bytes
#define BSON_VECTOR_HEADER_LEN 2
</pre>
<dl> 
<dt>•</dt> 
<dd>Byte length for a Vector with specific element type and count:</dd>
</dl> <h3>bson_vector_int8_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>int8</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_int8_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p> <h3>bson_vector_float32_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>float32</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_float32_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p> <h3>bson_vector_packed_bit_binary_data_length()</h3>
<p>Calculate the size of a BSON Binary field that would be needed to store a Vector with the indicated number of <b>packed_bit</b> elements.</p> <h3>Synopsis</h3> 
<pre>uint32_t
bson_vector_packed_bit_binary_data_length (size_t element_count);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>element_count</b>: Number of single-bit elements, as a <b>size_t</b>.</dd>
</dl><h3>Description</h3>
<p>Checks <b>element_count</b> against the maximum representable size, and calculates the required Binary size.</p> <h3>Returns</h3>
<p>On success, returns the required Binary size as a <b>uint32_t</b> greater than or equal to <b>BSON_VECTOR_HEADER_LEN</b>. This length includes the 2-byte Vector header, but not the Binary subtype header or any other BSON headers. If the <b>element_count</b> is too large to represent, returns 0.</p>
<dl> 
<dt>•</dt> 
<dd>Errors:</dd>
</dl> 
<pre>// Error &quot;domain&quot;
#define BSON_ERROR_VECTOR 4
</pre>
<h3>bson_vector_error_code_t</h3>
<p>BSON Error codes for BSON Binary Vector subtype operations that could fail in multiple ways.</p> <h3>Synopsis</h3> 
<pre>#define BSON_ERROR_VECTOR 4
typedef enum {
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE = 1,
  BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE = 2,
  BSON_VECTOR_ERROR_ARRAY_KEY = 3,
  BSON_VECTOR_ERROR_MAX_SIZE = 4,
} bson_vector_error_code_t;
</pre>
<h3>Description</h3>
<p>The error <b>code</b> values in <b>bson_vector_error_code_t</b> apply to bson_error_t values with a <b>category</b> of <b>BSON_ERROR_CATEGORY</b> and a <b>domain</b> of <b>BSON_ERROR_VECTOR</b>.</p> <ul> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_TYPE</b>: An element was encountered with incorrect type. Location and type details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_ELEMENT_VALUE</b>: An element was encountered with out-of-range value. Location and value details in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_ARRAY_KEY</b>: An input BSON Array did not contain the expected numeric key value. Expected and actual keys in <b>message</b>.</li> <li><b>BSON_VECTOR_ERROR_MAX_SIZE</b>: The BSON maximum document size would be exceeded. Equivalent to a failure from <b>bson_append_*</b> functions that do not return an <b>error</b>.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
