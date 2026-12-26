---

title: "bson_destroy(3)"
name: "bson_destroy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_destroy/"
description: "bson_destroy – The bson_destroy() function shall free an allocated bson_t structure."
---

<pre><code>void
bson_destroy (bson_t *bson);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bson</b>: A bson_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_destroy() function shall free an allocated bson_t structure. Does nothing if <b>bson</b> is NULL.</p>
<p>This function should always be called when you are done with a bson_t unless otherwise specified.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
