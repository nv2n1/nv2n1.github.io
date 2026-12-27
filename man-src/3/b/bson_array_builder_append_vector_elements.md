---
title: "bson_array_builder_append_vector_elements(3)"
name: "bson_array_builder_append_vector_elements"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_array_builder_append_vector_elements/"
description: "bson_array_builder_append_vector_elements – Converts the Vector pointed to by iter into elements of a plain BSON Array, written to builder."
---

<pre><code>bool
bson_array_builder_append_vector_elements (bson_array_builder_t *builder,
                                           const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts the Vector pointed to by <b>iter</b> into elements of a plain BSON Array, written to <b>builder</b>. This conversion is polymorphic: A converted element type will be chosen based on the type of the input Vector. For details, see the type-specific versions of this function.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_int8_elements()
bson_array_builder_append_vector_float32_elements()
bson_array_builder_append_vector_packed_bit_elements()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
