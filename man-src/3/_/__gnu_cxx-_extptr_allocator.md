---
title: "__gnu_cxx::_ExtPtr_allocator(3)"
name: "__gnu_cxx-_extptr_allocator"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-_extptr_allocator/"
description: "__gnu_cxx::_ExtPtr_allocator< _Tp > – An example allocator which uses a non-standard pointer type."
---

<p>__gnu_cxx::_ExtPtr_allocator&lt; _Tp &gt; – An example allocator which uses a non-standard pointer type.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;extptr_allocator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Pointer_adapter&lt; _Relative_pointer_impl&lt; const _Tp &gt; &gt; const_pointer
typedef const _Tp &amp; const_reference
typedef std::ptrdiff_t difference_type
typedef _Pointer_adapter&lt; _Relative_pointer_impl&lt; _Tp &gt; &gt; pointer
typedef _Tp &amp; reference
typedef std::size_t size_type
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>_ExtPtr_allocator (const _ExtPtr_allocator &amp;__rarg) noexcept template&lt;typename _Up&gt; _ExtPtr_allocator (const _ExtPtr_allocator&lt; _Up &gt; &amp;__rarg) noexcept const std::allocator&lt; _Tp &gt; &amp; _M_getUnderlyingImp () const const_pointer address (const_reference __x) const noexcept pointer address (reference __x) const noexcept pointer allocate (size_type __n, const void *=0) template&lt;typename _Up, typename... _Args&gt; void construct (_Up *__p, _Args &amp;&amp;... __args) template&lt;typename... _Args&gt; void construct (pointer __p, _Args &amp;&amp;... __args) void deallocate (pointer __p, size_type __n) template&lt;typename _Up&gt; void destroy (_Up *__p) void destroy (pointer __p) size_type max_size () const noexcept bool operator!= (const _ExtPtr_allocator &amp;__rarg) const template&lt;typename _Up&gt; bool operator!= (const _ExtPtr_allocator&lt; _Up &gt; &amp;__rarg) const bool operator== (const _ExtPtr_allocator &amp;__rarg) const template&lt;typename _Up&gt; bool operator== (const _ExtPtr_allocator&lt; _Up &gt; &amp;__rarg) const</p><h3>Friends</h3><pre><code>template&lt;typename _Up&gt; void swap (_ExtPtr_allocator&lt; _Up &gt; &amp;, _ExtPtr_allocator&lt; _Up &gt; &amp;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>class __gnu_cxx::_ExtPtr_allocator&lt; _Tp &gt;&quot;An example allocator which uses a non-standard pointer type.</p>
<p>This allocator specifies that containers use a 'relative pointer' as it's pointer type. (See ext/pointer.h) Memory allocation in this example is still performed using std::allocator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
