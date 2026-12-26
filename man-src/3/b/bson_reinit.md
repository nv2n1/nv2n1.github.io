---

title: "bson_reinit(3)"
name: "bson_reinit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reinit/"
description: "bson_reinit – Reinitializes a bson_t."
---

<pre><code>void
bson_reinit (bson_t *b);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>b</b>: A bson_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Reinitializes a bson_t.</p>
<p>If the bson_t structure contains a malloc()'d buffer, it may be reused. To be certain that any buffer is freed, always call bson_destroy() on any bson_t structure, whether initialized or reinitialized, after its final use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
