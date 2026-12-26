---

title: "bson_new(3)"
name: "bson_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_new/"
description: "bson_new – The bson_new() function shall create a new bson_t structure on the heap."
---

<pre><code>bson_t *
bson_new (void);</code></pre><h2>DESCRIPTION</h2>
<p>The bson_new() function shall create a new bson_t structure on the heap. It should be freed with bson_destroy() when it is no longer in use.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_t that should be freed with bson_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
