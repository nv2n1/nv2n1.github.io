---

title: "bson_realloc(3)"
name: "bson_realloc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_realloc/"
description: "bson_realloc – This is a portable realloc() wrapper."
---

<pre><code>void *
bson_realloc (void *mem, size_t num_bytes);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>mem</b>: A memory region.</li> <li><b>num_bytes</b>: A size_t containing the new requested size.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a portable <b>realloc()</b> wrapper.</p>
<p>If <b>num_bytes</b> is 0, then the allocation will be freed.</p>
<p>If there was a failure to allocate <b>num_bytes</b> bytes, the process will be aborted.</p>
<p><b>Warning:</b></p> <p>This function will abort on failure to allocate memory.</p><h2>RETURNS</h2>
<p>A pointer to a memory region which <i>HAS NOT</i> been zeroed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
