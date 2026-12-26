---

title: "bson_append_bool(3)"
name: "bson_append_bool"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_bool/"
description: "bson_append_bool – The bson_append_bool() function shall append a new element to bson containing the boolean provided."
---

<pre><code>#define BSON_APPEND_BOOL(b, key, val) \
   bson_append_bool (b, key, (int) strlen (key), val)
bool
bson_append_bool (bson_t *bson, const char *key, int key_length, bool value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: The name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> or -1 to use strlen().</li> <li><b>value</b>: true or false.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_bool() function shall append a new element to <b>bson</b> containing the boolean provided.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
