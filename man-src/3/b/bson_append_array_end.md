---

title: "bson_append_array_end(3)"
name: "bson_append_array_end"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_array_end/"
description: "bson_append_array_end – The bson_append_array_end() function shall complete the appending of an array field started with bson_append_array_begin()."
---

<pre><code>bool
bson_append_array_end (bson_t *bson, bson_t *child);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>child</b>: The bson_t initialized in a call to bson_append_array_begin().</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_array_end() function shall complete the appending of an array field started with bson_append_array_begin(). <b>child</b> is invalid after calling this function.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful.</p>
<p><b>See also:</b></p> <pre>bson_array_builder_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
