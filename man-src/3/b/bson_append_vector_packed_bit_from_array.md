---
title: "bson_append_vector_packed_bit_from_array(3)"
name: "bson_append_vector_packed_bit_from_array"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_vector_packed_bit_from_array/"
description: "bson_append_vector_packed_bit_from_array – Appends a new field to bson by converting an Array to a Vector of packed_bit elements."
---

<pre><code>#define BSON_APPEND_VECTOR_PACKED_BIT_FROM_ARRAY(b, key, iter, err) \
   bson_append_vector_packed_bit_from_array (b, key, (int) strlen (key), iter, err)
bool
bson_append_vector_packed_bit_from_array (bson_t *bson,
                                          const char *key,
                                          int key_length,
                                          const bson_iter_t *iter,
                                          bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>iter</b>: A bson_iter_t referencing array elements that will be converted.</li> <li><b>error</b>: Optional bson_error_t for detail about conversion failures.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends a new field to <b>bson</b> by converting an Array to a Vector of <b>packed_bit</b> elements.</p>
<p>For the conversion to succeed, every item in the Array must be either an integer (<b>BSON_TYPE_INT32</b> or <b>BSON_TYPE_INT64</b>) with the values <b>0</b> or <b>1</b>, or boolean (<b>BSON_TYPE_BOOL</b>). If any element has an incorrect type or an out-of-range value, the conversion fails with an <b>error</b> message providing details, and no changes are made to <b>bson</b>.</p>
<p>The provided <b>iter</b> must be positioned just prior to the first element of the BSON Array. If your input is a bare BSON Array, set up <b>iter</b> using bson_iter_init(). If the input is within a document field, use bson_iter_recurse().</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. On error, returns <b>false</b> and writes additional error information to <b>error</b> without modifying <b>bson</b>. The error will have a <b>domain</b> of <b>BSON_ERROR_VECTOR</b> and a <b>code</b> from bson_vector_error_code_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
