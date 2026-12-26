---

title: "bson_append_now_utc(3)"
name: "bson_append_now_utc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_now_utc/"
description: "bson_append_now_utc – The bson_append_now_utc() function is a helper to get the current date and time in UTC and append it to bson as a BSON_TYPE_DATE_TIME element."
---

<pre><code>bool
bson_append_now_utc (bson_t *bson, const char *key, int key_length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_now_utc() function is a helper to get the current date and time in UTC and append it to <b>bson</b> as a BSON_TYPE_DATE_TIME element.</p>
<p>This function calls bson_append_date_time() internally.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending the value grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
