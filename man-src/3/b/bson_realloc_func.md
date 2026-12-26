---

title: "bson_realloc_func(3)"
name: "bson_realloc_func"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_realloc_func/"
description: "bson_realloc_func – This is a prototype for pluggable realloc functions used through the Libbson library."
---

<pre><code>typedef void *(*bson_realloc_func) (void *mem, size_t num_bytes, void *ctx);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>mem</b>: A memory region.</li> <li><b>num_bytes</b>: A size_t containing the requested size.</li> <li><b>ctx</b>: A consumer-specific pointer or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a prototype for pluggable realloc functions used through the Libbson library. If you wish to use a custom allocator this is one way to do it. Additionally, bson_realloc_ctx() is a default implementation of this prototype.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
