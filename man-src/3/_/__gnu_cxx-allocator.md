---
title: "__gnu_cxx::allocator(3)"
name: "__gnu_cxx-allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-allocator/"
description: "__gnu_cxx::allocator< _Tp > – The standard allocator, as per C++03 [20.4.1]."
---

<p>__gnu_cxx::allocator&lt; _Tp &gt; – The <i>standard</i> allocator, as per C++03 [20.4.1].</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allocator.h&gt;</code></pre><p>Inherits __gnu_cxx::new_allocator&lt; _Tp &gt;.</p><h3>Public Types</h3><pre><code>typedef const _Tp * const_pointer
typedef const _Tp &amp; const_reference
typedef ptrdiff_t difference_type
using is_always_equal
typedef _Tp * pointer
using propagate_on_container_move_assignment
typedef _Tp &amp; reference
typedef size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>constexpr allocator (const allocator &amp;__a) noexcept template&lt;typename _Tp1&gt; constexpr allocator (const allocator&lt; _Tp1 &gt; &amp;) noexcept const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept _Tp * allocate (size_type __n, const void *=static_cast&lt; const void * &gt;(0)) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) noexcept(std::is_nothrow_constructible&lt; _Up, _Args... &gt;::value) void deallocate (_Tp *__p, size_type __t) template&lt;typename _Up&gt; void destroy (_Up *__p) noexcept(std::is_nothrow_destructible&lt; _Up &gt;::value) size_type max_size () const noexcept allocator &amp; operator= (const allocator &amp;)=default</p><h3>Friends</h3><p>constexpr bool operator!= (const allocator &amp;, const allocator &amp;) noexcept constexpr bool operator== (const allocator &amp;, const allocator &amp;) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::allocator&lt; _Tp &gt;&quot;The <i>standard</i> allocator, as per C++03 [20.4.1].</p>
<p>See https://gcc.gnu.org/onlinedocs/libstdc++/manual/memory.html#std.util.memory.allocator for further details.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> Type of allocated object.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
