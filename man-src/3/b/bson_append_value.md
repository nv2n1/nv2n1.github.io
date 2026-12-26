---

title: "bson_append_value(3)"
name: "bson_append_value"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_value/"
description: "bson_append_value – Appends a new field to bson by determining the boxed type in value."
---

<pre><code>#define BSON_APPEND_VALUE(b, key, val) \
   bson_append_value (b, key, (int) strlen (key), (val))
bool
bson_append_value (bson_t *bson,
                   const char *key,
                   int key_length,
                   const bson_value_t *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: A bson_value_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends a new field to <b>bson</b> by determining the boxed type in <b>value</b>. This is useful if you want to copy fields between documents but do not know the field type until runtime.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
