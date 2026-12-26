---

title: "bson_iter_double(3)"
name: "bson_iter_double"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_double/"
description: "bson_iter_double – Fetches the contents of a BSON_TYPE_DOUBLE field."
---

<pre><code>#define BSON_ITER_HOLDS_DOUBLE(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_DOUBLE)
double
bson_iter_double (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the contents of a BSON_TYPE_DOUBLE field.</p> <h2>RETURNS</h2>
<p>A double.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
