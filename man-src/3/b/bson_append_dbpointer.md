---

title: "bson_append_dbpointer(3)"
name: "bson_append_dbpointer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_dbpointer/"
description: "bson_append_dbpointer – The dbpointer field type is DEPRECATED and should only be used when interacting with legacy systems."
---

<pre><code>#define BSON_APPEND_DBPOINTER(b, key, coll, oid) \
   bson_append_dbpointer (b, key, (int) strlen (key), coll, oid)
bool
bson_append_dbpointer (bson_t *bson,
                       const char *key,
                       int key_length,
                       const char *collection,
                       const bson_oid_t *oid);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>collection</b>: The target collection name.</li> <li><b>oid</b>: The target document identifier.</li>
</ul><h2>DESCRIPTION</h2>
<p><b>Warning:</b></p> <p>The dbpointer field type is <i>DEPRECATED</i> and should only be used when interacting with legacy systems.</p><h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the array grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
