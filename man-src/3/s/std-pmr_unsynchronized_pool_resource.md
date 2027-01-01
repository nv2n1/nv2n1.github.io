---
title: "std::pmr_unsynchronized_pool_resource(3)"
name: "std-pmr_unsynchronized_pool_resource"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pmr_unsynchronized_pool_resource/"
description: "std::pmr::unsynchronized_pool_resource – A non-thread-safe memory resource that manages pools of fixed-size blocks."
---

<p>std::pmr::unsynchronized_pool_resource – A non-thread-safe memory resource that manages pools of fixed-size blocks.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;memory_resource&gt;</code></pre><p>Inherits std::pmr::memory_resource.</p><h3>Public Member Functions</h3><p>unsynchronized_pool_resource (const pool_options &amp;__opts) unsynchronized_pool_resource (const pool_options &amp;__opts, memory_resource *__upstream) unsynchronized_pool_resource (const unsynchronized_pool_resource &amp;)=delete unsynchronized_pool_resource (memory_resource *__upstream) void * allocate (size_t __bytes, size_t __alignment=_S_max_align) void deallocate (void *__p, size_t __bytes, size_t __alignment=_S_max_align) bool is_equal (const memory_resource &amp;__other) const noexcept unsynchronized_pool_resource &amp; operator= (const unsynchronized_pool_resource &amp;)=delete pool_options options () const noexcept void release () memory_resource * upstream_resource () const noexcept</p><h3>Protected Member Functions</h3><p>void * do_allocate (size_t __bytes, size_t __alignment) override void do_deallocate (void *__p, size_t __bytes, size_t __alignment) override bool do_is_equal (const memory_resource &amp;__other) const noexcept override</p><h2>Detailed Description</h2>
<p>A non-thread-safe memory resource that manages pools of fixed-size blocks.</p> <h2>Member Function Documentation</h2> <h3>void * std::pmr::unsynchronized_pool_resource::do_allocate (size_t __bytes, size_t __alignment) [override], [protected], [virtual]</h3>
<p>Implements <b>std::pmr::memory_resource</b>.</p> <h3>void std::pmr::unsynchronized_pool_resource::do_deallocate (void * __p, size_t __bytes, size_t __alignment) [override], [protected], [virtual]</h3>
<p>Implements <b>std::pmr::memory_resource</b>.</p> <h3>bool std::pmr::unsynchronized_pool_resource::do_is_equal (const memory_resource &amp; __other) const [inline], [override], [protected], [virtual], [noexcept]</h3>
<p>Implements <b>std::pmr::memory_resource</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
