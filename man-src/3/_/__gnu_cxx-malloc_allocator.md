---
title: "__gnu_cxx::malloc_allocator(3)"
name: "__gnu_cxx-malloc_allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-malloc_allocator/"
description: "__gnu_cxx::malloc_allocator< _Tp > – An allocator that uses malloc."
---

<p>__gnu_cxx::malloc_allocator&lt; _Tp &gt; – An allocator that uses malloc.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc_allocator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>constexpr malloc_allocator (const malloc_allocator &amp;) noexcept template&lt;typename _Tp1&gt; constexpr malloc_allocator (const malloc_allocator&lt; _Tp1 &gt; &amp;) noexcept const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept _Tp * allocate (size_type __n, const void *=0) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) noexcept(std::is_nothrow_constructible&lt; _Up, _Args... &gt;::value) void deallocate (_Tp *__p, size_type) template&lt;typename _Up&gt; void destroy (_Up *__p) noexcept(std::is_nothrow_destructible&lt; _Up &gt;::value) size_type max_size () const noexcept</p><h3>Friends</h3><p>template&lt;typename _Up&gt; constexpr bool operator!= (const malloc_allocator &amp;, const malloc_allocator&lt; _Up &gt; &amp;) noexcept template&lt;typename _Up&gt; constexpr bool operator== (const malloc_allocator &amp;, const malloc_allocator&lt; _Up &gt; &amp;) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::malloc_allocator&lt; _Tp &gt;&quot;An allocator that uses malloc.</p>
<p>This is precisely the allocator defined in the C++ Standard.</p>
<ul> <li>all allocation calls malloc</li> <li>all deallocation calls free</li>
</ul>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
