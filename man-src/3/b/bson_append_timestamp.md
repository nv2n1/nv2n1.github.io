---

title: "bson_append_timestamp(3)"
name: "bson_append_timestamp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_timestamp/"
description: "bson_append_timestamp – This function is not similar in functionality to bson_append_date_time()."
---

<pre><code>#define BSON_APPEND_TIMESTAMP(b, key, val, inc) \
   bson_append_timestamp (b, key, (int) strlen (key), val, inc)
bool
bson_append_timestamp (bson_t *bson,
                       const char *key,
                       int key_length,
                       uint32_t timestamp,
                       uint32_t increment);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>timestamp</b>: A uint32_t.</li> <li><b>increment</b>: A uint32_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is not similar in functionality to bson_append_date_time(). Timestamp elements are different in that they include only second precision and an increment field.</p>
<p>They are primarily used for intra-MongoDB server communication.</p>
<p>The bson_append_timestamp() function shall append a new element of type BSON_TYPE_TIMESTAMP.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
