---

title: "bson_iter_value(3)"
name: "bson_iter_value"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_value/"
description: "bson_iter_value – Fetches the value for the currently observed type as a boxed type."
---

<pre><code>const bson_value_t *
bson_iter_value (bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the value for the currently observed type as a boxed type. This allows passing around the value without knowing the type at runtime.</p>
<p>If the bson_iter_t is further modified, the bson_value_t is invalidated.</p> <h2>RETURNS</h2>
<p>A bson_value_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
