---

title: "bson_append_double(3)"
name: "bson_append_double"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_double/"
description: "bson_append_double – The bson_append_double() function shall append a new element to a bson document of type double."
---

<pre><code>#define BSON_APPEND_DOUBLE(b, key, val) \
   bson_append_double (b, key, (int) strlen (key), val)
bool
bson_append_double (bson_t *bson,
                    const char *key,
                    int key_length,
                    double value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: A double value to append.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_double() function shall append a new element to a bson document of type <b>double</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>value</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
