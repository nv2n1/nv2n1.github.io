---
title: "bson_append_array_from_vector_packed_bit(3)"
name: "bson_append_array_from_vector_packed_bit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array_from_vector_packed_bit/"
description: "bson_append_array_from_vector_packed_bit – Converts the Vector pointed to by view into a plain BSON Array, written to bson under the name key."
---

<pre><code>#define BSON_APPEND_ARRAY_FROM_VECTOR_PACKED_BIT(b, key, view) \
   bson_append_array_from_vector_packed_bit (b, key, (int) strlen (key), view)
bool
bson_append_array_from_vector_packed_bit (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          bson_vector_packed_bit_const_view_t view);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>view</b>: A bson_vector_packed_bit_const_view_t pointing to validated <b>packed_bit</b> BSON Binary Vector subtype data.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts the Vector pointed to by <b>view</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_packed_bit_elements()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
