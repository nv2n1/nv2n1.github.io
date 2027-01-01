---
title: "__gnu_cxx::__pool_alloc(3)"
name: "__gnu_cxx-__pool_alloc"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-__pool_alloc/"
description: "__gnu_cxx::__pool_alloc< _Tp > – Allocator using a memory pool with a single lock."
---

<p>__gnu_cxx::__pool_alloc&lt; _Tp &gt; – Allocator using a memory pool with a single lock.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pool_allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::__pool_alloc_base.</p><h3>Public Types</h3><pre><code>typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>__pool_alloc (const __pool_alloc &amp;) noexcept template&lt;typename _Tp1&gt; __pool_alloc (const __pool_alloc&lt; _Tp1 &gt; &amp;) noexcept const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept pointer allocate (size_type __n, const void *=0) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) void deallocate (pointer __p, size_type __n) template&lt;typename _Up&gt; void destroy (_Up *__p) size_type max_size () const noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::__pool_alloc&lt; _Tp &gt;&quot;Allocator using a memory pool with a single lock.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
