---

title: "bson_new_from_json(3)"
name: "bson_new_from_json"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_new_from_json/"
description: "bson_new_from_json – The bson_new_from_json() function allocates and initializes a new bson_t by parsing the JSON found in data."
---

<pre><code>bson_t *
bson_new_from_json (const uint8_t *data, ssize_t len, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>data</b>: A UTF-8 encoded string containing valid JSON.</li> <li><b>len</b>: The length of <b>data</b> in bytes excluding a trailing <b>\0</b> or -1 to determine the length with <b>strlen()</b>.</li> <li><b>error</b>: An optional location for a bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_new_from_json()</b> function allocates and initializes a new bson_t by parsing the JSON found in <b>data</b>. Only a single JSON object may exist in <b>data</b> or an error will be set and NULL returned.</p>
<p>Deprecated behavior: If there are multiple comma-separated JSONs in <b>data</b>, the keys from all JSONs are merged in the returned BSON. For example, <b>{&quot;a&quot;: 1},{&quot;b&quot;: 2}</b> is parsed as <b>{&quot;a&quot;: 1, &quot;b&quot;: 2}</b>. If the first character encountered after the last valid JSON object is <b>{</b>, all following characters are ignored and no error is set. Otherwise, an error will be set and NULL returned. Errors ------</p>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_t if successful, otherwise NULL and <b>error</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
