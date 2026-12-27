---
title: "bson_aligned_alloc0(3)"
name: "bson_aligned_alloc0"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_aligned_alloc0/"
description: "bson_aligned_alloc0 – This is a portable aligned_alloc() wrapper that also sets the memory to zero."
---

<pre><code>void *
bson_aligned_alloc0 (size_t alignment, size_t num_bytes);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>alignment</b>: The alignment of the allocated bytes of memory. Must be a power of 2 and a multiple of <b>sizeof (void *)</b>.</li> <li><b>num_bytes</b>: The number of bytes to allocate. Must be a multiple of <b>alignment</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This is a portable <b>aligned_alloc()</b> wrapper that also sets the memory to zero.</p>
<p>If there was a failure to allocate <b>num_bytes</b> bytes aligned to <b>alignment</b>, the process will be aborted.</p>
<p><b>Warning:</b></p> <p>This function will abort on failure to allocate memory.</p><h2>RETURNS</h2>
<p>A pointer to a memory region which <i>HAS</i> been zeroed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
