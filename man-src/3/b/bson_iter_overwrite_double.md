---

title: "bson_iter_overwrite_double(3)"
name: "bson_iter_overwrite_double"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_overwrite_double/"
description: "bson_iter_overwrite_double – The bson_iter_overwrite_double() function shall overwrite the contents of a BSON_TYPE_DOUBLE element in place."
---

<pre><code>void
bson_iter_overwrite_double (bson_iter_t *iter, double value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>value</b>: The new double value.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_overwrite_double() function shall overwrite the contents of a BSON_TYPE_DOUBLE element in place.</p>
<p>This may only be done when the underlying bson document allows mutation.</p>
<p>It is a programming error to call this function when <b>iter</b> is not observing an element of type BSON_TYPE_DOUBLE.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
