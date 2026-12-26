---

title: "bson_iter_as_int64(3)"
name: "bson_iter_as_int64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_as_int64/"
description: "bson_iter_as_int64 – The bson_iter_as_int64() function shall return the contents of the current element as if it were a BSON_TYPE_INT64 element."
---

<pre><code>int64_t
bson_iter_as_int64 (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_as_int64()</b> function shall return the contents of the current element as if it were a BSON_TYPE_INT64 element. The currently supported casts include:</p> <ul> <li>BSON_TYPE_BOOL</li> <li>BSON_TYPE_DOUBLE</li> <li>BSON_TYPE_INT32</li> <li>BSON_TYPE_INT64</li>
</ul><h2>RETURNS</h2>
<p>A 64-bit signed integer.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
