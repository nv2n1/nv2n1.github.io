---
title: "std::pmr_memory_resource(3)"
name: "std-pmr_memory_resource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pmr_memory_resource/"
description: "std::pmr::memory_resource – Class memory_resource."
---

<p>std::pmr::memory_resource – Class memory_resource.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;memory_resource&gt;</code></pre><p>Inherited by , and std::pmr::synchronized_pool_resource.</p><h3>Public Member Functions</h3><p>memory_resource (const memory_resource &amp;)=default void * allocate (size_t __bytes, size_t __alignment=_S_max_align) void deallocate (void *__p, size_t __bytes, size_t __alignment=_S_max_align) bool is_equal (const memory_resource &amp;__other) const noexcept memory_resource &amp; operator= (const memory_resource &amp;)=default</p><h2>Detailed Description</h2>
<p>Class memory_resource.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
