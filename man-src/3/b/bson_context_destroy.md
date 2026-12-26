---

title: "bson_context_destroy(3)"
name: "bson_context_destroy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_context_destroy/"
description: "bson_context_destroy – The bson_context_destroy() function shall release all resources associated with context."
---

<pre><code>void
bson_context_destroy (bson_context_t *context);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>context</b>: A bson_context_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>bson_context_destroy()</b> function shall release all resources associated with <b>context</b>. Does nothing if <b>context</b> is NULL.</p>
<p>This should be called when you are no longer using a bson_context_t that you have allocated with bson_context_new().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
