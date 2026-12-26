---

title: "bson_realloc_ctx(3)"
name: "bson_realloc_ctx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_realloc_ctx/"
description: "bson_realloc_ctx – This function is identical to bson_realloc() except it takes a context parameter."
---

<pre><code>void *
bson_realloc_ctx (void *mem, size_t num_bytes, void *ctx);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>mem</b>: A memory region.</li> <li><b>num_bytes</b>: A size_t containing the requested size.</li> <li><b>ctx</b>: A consumer-specific pointer or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is identical to bson_realloc() except it takes a context parameter. This is useful when working with pooled or specific memory allocators.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
