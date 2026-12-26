---

title: "bson_oid_hash(3)"
name: "bson_oid_hash"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_hash/"
description: "bson_oid_hash – Generates a hash code for oid suitable for a hashtable."
---

<pre><code>uint32_t
bson_oid_hash (const bson_oid_t *oid);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>oid</b>: A bson_oid_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Generates a hash code for <b>oid</b> suitable for a hashtable.</p> <h2>RETURNS</h2>
<p>A 32-bit hash code.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
