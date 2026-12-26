---

title: "bson_append_code(3)"
name: "bson_append_code"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_code/"
description: "bson_append_code – The bson_append_code() function shall append a new element to bson using the UTF-8 encoded javascript provided."
---

<pre><code>#define BSON_APPEND_CODE(b, key, val) \
   bson_append_code (b, key, (int) strlen (key), val)
bool
bson_append_code (bson_t *bson,
                  const char *key,
                  int key_length,
                  const char *javascript);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: The key name.</li> <li><b>key_length</b>: The length of <b>key</b> or -1 to use strlen().</li> <li><b>javascript</b>: A UTF-8 encoded string containing the javascript.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_code() function shall append a new element to <b>bson</b> using the UTF-8 encoded <b>javascript</b> provided. <b>javascript</b> must be a NULL terminated C string.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>javascript</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
