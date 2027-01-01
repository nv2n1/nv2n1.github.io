---
title: "__gnu_cxx::new_allocator(3)"
name: "__gnu_cxx-new_allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-new_allocator/"
description: "__gnu_cxx::new_allocator< _Tp > – An allocator that uses global new, as per C++03 [20.4.1]."
---

<p>__gnu_cxx::new_allocator&lt; _Tp &gt; – An allocator that uses global new, as per C++03 [20.4.1].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;new_allocator.h&gt;</code></pre><p>Inherited by std::allocator&lt; _Up &gt;, std::allocator&lt; _Tp1 &gt;, std::allocator&lt; value_type &gt;, std::allocator&lt; const _Tp &gt;, std::allocator&lt; const volatile _Tp &gt;, std::allocator&lt; void &gt;, std::allocator&lt; volatile _Tp &gt;, and std::allocator&lt; _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Tp * pointer
typedef std::true_type propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>constexpr new_allocator (const new_allocator &amp;) noexcept template&lt;typename _Tp1&gt; constexpr new_allocator (const new_allocator&lt; _Tp1 &gt; &amp;) noexcept const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept _Tp * allocate (size_type __n, const void *=static_cast&lt; const void * &gt;(0)) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) noexcept(std::is_nothrow_constructible&lt; _Up, _Args... &gt;::value) void deallocate (_Tp *__p, size_type __t) template&lt;typename _Up&gt; void destroy (_Up *__p) noexcept(std::is_nothrow_destructible&lt; _Up &gt;::value) size_type max_size () const noexcept</p><h3>Friends</h3><p>template&lt;typename _Up&gt; constexpr bool operator!= (const new_allocator &amp;, const new_allocator&lt; _Up &gt; &amp;) noexcept template&lt;typename _Up&gt; constexpr bool operator== (const new_allocator &amp;, const new_allocator&lt; _Up &gt; &amp;) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::new_allocator&lt; _Tp &gt;&quot;An allocator that uses global new, as per C++03 [20.4.1].</p>
<p>This is precisely the allocator defined in the C++ Standard.</p>
<ul> <li>all allocation calls operator new</li> <li>all deallocation calls operator delete</li>
</ul>
<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of allocated object.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
