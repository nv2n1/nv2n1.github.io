---

title: "bson_iter_as_bool(3)"
name: "bson_iter_as_bool"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_as_bool/"
description: "bson_iter_as_bool – Fetches the current field as if it were a boolean."
---

<pre><code>bool
bson_iter_as_bool (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the current field as if it were a boolean.</p>
<p><b>bson_iter_as_bool()</b> currently knows how to determine a boolean value from the following types:</p> <ul> <li>BSON_TYPE_BOOL</li> <li>BSON_TYPE_DOUBLE</li> <li>BSON_TYPE_INT32</li> <li>BSON_TYPE_INT64</li> <li>BSON_TYPE_NULL</li> <li>BSON_TYPE_UNDEFINED</li> <li>BSON_TYPE_UTF8</li>
</ul><p>BSON_TYPE_UTF8 will always equate to <b>true</b>.</p> <h2>RETURNS</h2>
<p>true if the field equates to non-zero.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
