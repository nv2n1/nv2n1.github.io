---

title: "bson_value_destroy(3)"
name: "bson_value_destroy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_value_destroy/"
description: "bson_value_destroy – Releases any resources associated with value."
---

<pre><code>void
bson_value_destroy (bson_value_t *value);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>value</b>: A bson_value_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Releases any resources associated with <b>value</b>. Does nothing if <b>value</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
