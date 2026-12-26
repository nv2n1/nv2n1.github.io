---

title: "bson_append_utf8(3)"
name: "bson_append_utf8"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_utf8/"
description: "bson_append_utf8 – The bson_append_utf8() function shall append a UTF-8 encoded string to bson."
---

<pre><code>#define BSON_APPEND_UTF8(b, key, val) \
   bson_append_utf8 (b, key, (int) strlen (key), val, (int) strlen (val))
bool
bson_append_utf8 (bson_t *bson,
                  const char *key,
                  int key_length,
                  const char *value,
                  int length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: A UTF-8 encoded string.</li> <li><b>length</b>: The number of bytes in <b>value</b> excluding the trailing <b>\0</b>, or -1 to determine the length with <b>strlen()</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_utf8() function shall append a UTF-8 encoded string to <b>bson</b>.</p>
<p><b>value</b> <i>MUST</i> be valid UTF-8.</p>
<p>Some UTF-8 implementations allow for <b>\0</b> to be contained within the string (excluding the termination <b>\0</b>. This is allowed, but remember that it could cause issues with communicating with external systems that do not support it.</p>
<p>It is suggested to use modified UTF-8 which uses a 2 byte representation for embedded <b>\0</b> within the string. This will allow these UTF-8 encoded strings to used with many libc functions.</p>
<p>Due to legacy behavior, passing <b>NULL</b> for <b>value</b> appends a null value, <i>not</i> a UTF8 value. To append a null value directly, prefer using bson_append_null().</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
