---

title: "bson_append_binary(3)"
name: "bson_append_binary"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_binary/"
description: "bson_append_binary – The bson_append_binary() function shall append a new element to bson containing the binary data provided."
---

<pre><code>#define BSON_APPEND_BINARY(b, key, subtype, val, len) \
   bson_append_binary (b, key, (int) strlen (key), subtype, val, len)
bool
bson_append_binary (bson_t *bson,
                    const char *key,
                    int key_length,
                    bson_subtype_t subtype,
                    const uint8_t *binary,
                    uint32_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: The key name.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes or -1 to use strlen().</li> <li><b>subtype</b>: A bson_subtype_t indicating the binary subtype.</li> <li><b>binary</b>: A buffer to embed as binary data. May be <b>NULL</b> for an empty binary value.</li> <li><b>length</b>: The length of <b>buffer</b> in bytes. Must be <b>0</b> if <b>binary</b> is NULL.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_binary() function shall append a new element to <b>bson</b> containing the binary data provided.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>binary</b> grows <b>bson</b> larger than INT32_MAX.</p>
<p><b>See also:</b></p> <pre>bson_append_binary_uninit()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
