---

title: "bson_reader_destroy_func_t(3)"
name: "bson_reader_destroy_func_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_destroy_func_t/"
description: "bson_reader_destroy_func_t – An optional callback function that will be called when a bson_reader_t created with bson_reader_new_from_handle() is destroyed with bson_reader_destroy()."
---

<pre><code>typedef void (*bson_reader_destroy_func_t) (void *handle);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>handle</b>: The opaque handle provided to bson_reader_new_from_handle().</dd>
</dl><h2>DESCRIPTION</h2>
<p>An optional callback function that will be called when a bson_reader_t created with bson_reader_new_from_handle() is destroyed with bson_reader_destroy().</p>
<p>The handle used when creating the reader is passed to this callback.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
