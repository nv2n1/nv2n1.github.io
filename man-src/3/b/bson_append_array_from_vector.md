---
title: "bson_append_array_from_vector(3)"
name: "bson_append_array_from_vector"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array_from_vector/"
description: "bson_append_array_from_vector – Converts the Vector pointed to by iter into a plain BSON Array, written to bson under the name key."
---

<pre><code>#define BSON_APPEND_ARRAY_FROM_VECTOR(b, key, iter) \
   bson_append_array_from_vector (b, key, (int) strlen (key), iter)
bool
bson_append_array_from_vector (bson_t *bson,
                               const char *key,
                               int key_length,
                               const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t pointing to any supported BSON Binary Vector subtype field.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts the Vector pointed to by <b>iter</b> into a plain BSON Array, written to <b>bson</b> under the name <b>key</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX, or if <b>iter</b> doesn't point to a valid recognized Vector type.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_append_vector_elements()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
