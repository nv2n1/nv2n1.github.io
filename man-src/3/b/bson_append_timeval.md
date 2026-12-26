---

title: "bson_append_timeval(3)"
name: "bson_append_timeval"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_timeval/"
description: "bson_append_timeval – The bson_append_timeval() function is a helper that takes a struct timeval instead of milliseconds since the UNIX epoch."
---

<pre><code>#define BSON_APPEND_TIMEVAL(b, key, val) \
   bson_append_timeval (b, key, (int) strlen (key), val)
bool
bson_append_timeval (bson_t *bson,
                     const char *key,
                     int key_length,
                     struct timeval *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: A struct timeval.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_timeval() function is a helper that takes a <b>struct timeval</b> instead of milliseconds since the UNIX epoch.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
