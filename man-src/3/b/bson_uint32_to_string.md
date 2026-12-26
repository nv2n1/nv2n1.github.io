---

title: "bson_uint32_to_string(3)"
name: "bson_uint32_to_string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_uint32_to_string/"
description: "bson_uint32_to_string – Converts value to a string."
---

<pre><code>size_t
bson_uint32_to_string (uint32_t value,
                       const char **strptr,
                       char *str,
                       size_t size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>value</b>: A uint32_t.</li> <li><b>strptr</b>: A location for the resulting string pointer.</li> <li><b>str</b>: A location to buffer the string.</li> <li><b>size</b>: A size_t containing the size of <b>str</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts <b>value</b> to a string.</p>
<p>If <b>value</b> is from 0 to 999, it will use a constant string in the data section of the library.</p>
<p>If not, a string will be formatted using <b>str</b> and <b>snprintf()</b>.</p>
<p><b>strptr</b> will always be set. It will either point to <b>str</b> or a constant string. Use this as your key.</p> <h2>ARRAY ELEMENT KEY BUILDING</h2>
<p>Each element in a BSON array has a monotonic string key like <b>&quot;0&quot;</b>, <b>&quot;1&quot;</b>, etc. This function is optimized for generating such string keys.</p> 
<pre>char str[16];
const char *key;
uint32_t i;
for (i = 0; i &lt; 10; i++) {
   bson_uint32_to_string (i, &amp;key, str, sizeof str);
   printf (&quot;Key: %s\n&quot;, key);
}
</pre>
<h2>RETURNS</h2>
<p>The number of bytes in the resulting string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
