---

title: "bson_append_date_time(3)"
name: "bson_append_date_time"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_date_time/"
description: "bson_append_date_time – The bson_append_date_time() function shall append a new element to a bson document containing a date and time with no timezone information."
---

<pre><code>#define BSON_APPEND_DATE_TIME(b, key, val) \
   bson_append_date_time (b, key, (int) strlen (key), val)
bool
bson_append_date_time (bson_t *bson,
                       const char *key,
                       int key_length,
                       int64_t value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: The date and time as specified in milliseconds since the UNIX epoch.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_date_time() function shall append a new element to a <b>bson</b> document containing a date and time with no timezone information. <b>value</b> is assumed to be in UTC format of milliseconds since the UNIX epoch. <b>value</b> <i>MAY</i> be negative.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>value</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
