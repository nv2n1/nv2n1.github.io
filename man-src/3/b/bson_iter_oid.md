---

title: "bson_iter_oid(3)"
name: "bson_iter_oid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_oid/"
description: "bson_iter_oid – Fetches the bson_oid_t for a BSON_TYPE_OID element."
---

<pre><code>#define BSON_ITER_HOLDS_OID(iter) (bson_iter_type ((iter)) == BSON_TYPE_OID)
const bson_oid_t *
bson_iter_oid (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the bson_oid_t for a BSON_TYPE_OID element. You should verify it is an element of type BSON_TYPE_OID before calling this function.</p> <h2>RETURNS</h2>
<p>A bson_oid_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
