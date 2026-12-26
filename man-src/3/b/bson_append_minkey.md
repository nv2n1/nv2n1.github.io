---

title: "bson_append_minkey(3)"
name: "bson_append_minkey"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_minkey/"
description: "bson_append_minkey – The bson_append_minkey() function shall append an element of type BSON_TYPE_MINKEY to a bson document."
---

<pre><code>#define BSON_APPEND_MINKEY(b, key) \
   bson_append_minkey (b, key, (int) strlen (key))
bool
bson_append_minkey (bson_t *bson, const char *key, int key_length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_minkey() function shall append an element of type BSON_TYPE_MINKEY to a bson document. This is primarily used in queries and unlikely to be used when storing a document to MongoDB.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
