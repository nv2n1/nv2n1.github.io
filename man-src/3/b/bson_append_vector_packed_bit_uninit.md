---
title: "bson_append_vector_packed_bit_uninit(3)"
name: "bson_append_vector_packed_bit_uninit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_vector_packed_bit_uninit/"
description: "bson_append_vector_packed_bit_uninit – Appends a new field to bson by allocating a Vector with the indicated number of packed_bit elements."
---

<pre><code>#define BSON_APPEND_VECTOR_PACKED_BIT_UNINIT(b, key, count, view) \
   bson_append_vector_packed_bit_uninit (b, key, (int) strlen (key), count, view)
bool
bson_append_vector_packed_bit_uninit (bson_t *bson,
                                      const char *key,
                                      int key_length,
                                      size_t element_count,
                                      bson_vector_packed_bit_view_t *view_out);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>element_count</b>: Number of elements to allocate space for.</li> <li><b>view_out</b>: Receives a bson_vector_packed_bit_view_t with uninitialized elements.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends a new field to <b>bson</b> by allocating a Vector with the indicated number of <b>packed_bit</b> elements. The elements will be uninitialized. On success, the caller must write every element in the Vector if the resulting bson_t is to be used.</p>
<p>The view written to <b>*view_out</b> is only valid until <b>bson</b> is otherwise modified or freed.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
