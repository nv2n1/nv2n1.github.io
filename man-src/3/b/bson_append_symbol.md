---

title: "bson_append_symbol(3)"
name: "bson_append_symbol"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_symbol/"
description: "bson_append_symbol – Appends a new field to bson of type BSON_TYPE_SYMBOL."
---

<pre><code>#define BSON_APPEND_SYMBOL(b, key, val) \
   bson_append_symbol (b, key, (int) strlen (key), val, (int) strlen (val))
bool
bson_append_symbol (bson_t *bson,
                    const char *key,
                    int key_length,
                    const char *value,
                    int length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: The symbol.</li> <li><b>length</b>: A length of <b>symbol</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends a new field to <b>bson</b> of type BSON_TYPE_SYMBOL. This BSON type is deprecated and should not be used in new code.</p>
<p>Due to legacy behavior, passing <b>NULL</b> for <b>value</b> appends a null value, <i>not</i> a symbol value. To append a null value directly, prefer using bson_append_null().</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
