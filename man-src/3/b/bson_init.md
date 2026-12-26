---

title: "bson_init(3)"
name: "bson_init"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_init/"
description: "bson_init – The bson_init() function shall initialize a bson_t that is placed on the stack."
---

<pre><code>void
bson_init (bson_t *b);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>b</b>: A bson_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The bson_init() function shall initialize a bson_t that is placed on the stack. This is equivalent to initializing a bson_t to <b>BSON_INITIALIZER</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
