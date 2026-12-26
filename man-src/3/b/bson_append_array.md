---

title: "bson_append_array(3)"
name: "bson_append_array"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array/"
description: "bson_append_array – The bson_append_array() function shall append array to bson using the specified key."
---

<pre><code>#define BSON_APPEND_ARRAY(b, key, val) \
   bson_append_array (b, key, (int) strlen (key), val)
bool
bson_append_array (bson_t *bson,
                   const char *key,
                   int key_length,
                   const bson_t *array);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>array</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_array() function shall append <b>array</b> to <b>bson</b> using the specified key. The type of the field will be an array, but it is the responsibility of the caller to ensure that the keys of <b>array</b> are properly formatted with string keys such as &quot;0&quot;, &quot;1&quot;, &quot;2&quot; and so forth.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function fails if appending the array grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
