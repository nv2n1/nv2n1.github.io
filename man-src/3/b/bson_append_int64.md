---

title: "bson_append_int64(3)"
name: "bson_append_int64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_int64/"
description: "bson_append_int64 – The bson_append_int64() function shall append a new element to bson containing a 64-bit signed integer."
---

<pre><code>#define BSON_APPEND_INT64(b, key, val) \
   bson_append_int64 (b, key, (int) strlen (key), val)
bool
bson_append_int64 (bson_t *bson,
                   const char *key,
                   int key_length,
                   int64_t value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: An int64_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_int64() function shall append a new element to <b>bson</b> containing a 64-bit signed integer.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>value</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
