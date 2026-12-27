---
title: "bson_array_builder_append_vector_packed_bit_elements(3)"
name: "bson_array_builder_append_vector_packed_bit_elements"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_array_builder_append_vector_packed_bit_elements/"
description: "bson_array_builder_append_vector_packed_bit_elements – Converts the Vector pointed to by view into elements of a plain BSON Array, written to builder."
---

<pre><code>bool
bson_array_builder_append_vector_packed_bit_elements (bson_array_builder_t *builder,
                                                      bson_vector_packed_bit_const_view_t view);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>builder</b>: A valid bson_array_builder_t.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts the Vector pointed to by <b>view</b> into elements of a plain BSON Array, written to <b>builder</b>. Every element will be <b>0</b> or <b>1</b> written as a <b>BSON_TYPE_INT32</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_array_from_vector()
bson_array_builder_append_vector_elements()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
