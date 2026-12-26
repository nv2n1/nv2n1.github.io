---

title: "bson_iter_int64(3)"
name: "bson_iter_int64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_int64/"
description: "bson_iter_int64 – Fetches the value from a BSON_TYPE_INT64 field."
---

<pre><code>#define BSON_ITER_HOLDS_INT64(iter) (bson_iter_type ((iter)) == BSON_TYPE_INT64)
int64_t
bson_iter_int64 (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the value from a BSON_TYPE_INT64 field. You should verify that this is a BSON_TYPE_INT64 field before calling this function.</p> <h2>RETURNS</h2>
<p>A 64-bit integer.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
