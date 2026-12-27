---
title: "bson_append_array_unsafe_begin(3)"
name: "bson_append_array_unsafe_begin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array_unsafe_begin/"
description: "bson_append_array_unsafe_begin – The bson_append_array_unsafe_begin() function shall begin appending an array field to bson."
---

<pre><code>#define BSON_APPEND_ARRAY_UNSAFE_BEGIN(b, key, child) \
   bson_append_array_unsafe_begin (b, key, (int) strlen (key), child)
bool
bson_append_array_unsafe_begin (bson_t *bson,
                                const char *key,
                                int key_length,
                                bson_t *child);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: A string containing the name for the key.</li> <li><b>key_length</b>: The length of <b>key</b> or -1 to call <b>strlen()</b>.</li> <li><b>child</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_array_unsafe_begin() function shall begin appending an array field to <b>bson</b>. This allows for incrementally building a sub-array. Doing so will generally yield better performance as you will serialize to a single buffer. When done building the sub-array, the caller <i>MUST</i> call bson_append_array_end().</p>
<p>The caller is responsible for generating array element keys correctly (&quot;0&quot;, &quot;1&quot;, &quot;2&quot;, ...). For generating array element keys, see bson_uint32_to_string().</p>
<p>Consider using bson_array_builder_t to append an array without needing to generate array element keys.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
