---
title: "__gnu_cxx::debug_allocator(3)"
name: "__gnu_cxx-debug_allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-debug_allocator/"
description: "__gnu_cxx::debug_allocator< _Alloc > – A meta-allocator with debugging bits."
---

<p>__gnu_cxx::debug_allocator&lt; _Alloc &gt; – A meta-allocator with debugging bits.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;debug_allocator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Traits::const_pointer const_pointer
typedef _Traits::const_reference const_reference
typedef _Traits::difference_type difference_type
typedef _Traits::pointer pointer
typedef _Traits::reference reference
typedef _Traits::size_type size_type
typedef _Traits::value_type value_type</code></pre><h3>Public Member Functions</h3><pre><code>debug_allocator (const _Alloc &amp;__a)
template&lt;typename _Alloc2&gt; debug_allocator (const debug_allocator&lt; _Alloc2 &gt; &amp;__a2, typename __convertible&lt; _Alloc2 &gt;::__type=0)
pointer allocate (size_type __n)
pointer allocate (size_type __n, const void *__hint)
template&lt;typename _Tp, typename... _Args&gt; void construct (_Tp *__p, _Args &amp;&amp;... __args)
void construct (pointer __p, const value_type &amp;__val)
void deallocate (pointer __p, size_type __n)
template&lt;typename _Tp&gt; void destroy (_Tp *__p)
size_type max_size () const throw ()</code></pre><h3>Friends</h3><p>template&lt;typename _Alloc2&gt; bool operator!= (const debug_allocator &amp;__lhs, const debug_allocator&lt; _Alloc2 &gt; &amp;__rhs) noexcept template&lt;typename _Alloc2&gt; bool operator== (const debug_allocator &amp;__lhs, const debug_allocator&lt; _Alloc2 &gt; &amp;__rhs) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Alloc&gt;</h3>
<p>class __gnu_cxx::debug_allocator&lt; _Alloc &gt;&quot;A meta-allocator with debugging bits.</p>
<p>This is precisely the allocator defined in the C++03 Standard.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
