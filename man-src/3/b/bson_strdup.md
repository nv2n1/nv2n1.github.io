---

title: "bson_strdup(3)"
name: "bson_strdup"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strdup/"
description: "bson_strdup – Copies str into a new string."
---

<pre><code>char *
bson_strdup (const char *str);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>str</b>: A string.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Copies <b>str</b> into a new string. If <b>str</b> is NULL, then NULL is returned.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
