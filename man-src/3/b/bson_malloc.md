---

title: "bson_malloc(3)"
name: "bson_malloc"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_malloc/"
description: "bson_malloc – This is a portable malloc() wrapper."
---

<pre><code>void *
bson_malloc (size_t num_bytes);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>num_bytes</b>: A size_t containing the number of bytes to allocate.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This is a portable <b>malloc()</b> wrapper.</p>
<p>If there was a failure to allocate <b>num_bytes</b> bytes, the process will be aborted.</p>
<p><b>Warning:</b></p> <p>This function will abort on failure to allocate memory.</p><h2>RETURNS</h2>
<p>A pointer to a memory region which <i>HAS NOT</i> been zeroed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
