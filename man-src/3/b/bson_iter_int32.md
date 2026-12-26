---

title: "bson_iter_int32(3)"
name: "bson_iter_int32"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_int32/"
description: "bson_iter_int32 – Fetches the value from a BSON_TYPE_INT32 element."
---

<pre><code>#define BSON_ITER_HOLDS_INT32(iter) (bson_iter_type ((iter)) == BSON_TYPE_INT32)
int32_t
bson_iter_int32 (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the value from a BSON_TYPE_INT32 element. You should verify that the field is a BSON_TYPE_INT32 field before calling this function.</p> <h2>RETURNS</h2>
<p>A 32-bit integer.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
