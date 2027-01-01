---
title: "std::_Vector_base(3)"
name: "std-_vector_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_vector_base/"
description: "std::_Vector_base< _Tp, _Alloc > – See bits/stl_deque.h's _Deque_base for an explanation."
---

<p>std::_Vector_base&lt; _Tp, _Alloc &gt; – See bits/stl_deque.h's _Deque_base for an explanation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_vector.h&gt;</code></pre><p>Inherited by std::vector&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt; [protected], std::vector&lt; sub_match&lt; _Bi_iter &gt;, _Alloc &gt; [protected], std::vector&lt; sub_match&lt; _BiIter &gt;, _Alloc &gt; [protected], std::vector&lt; _Node *, _Nodeptr_Alloc &gt; [protected], std::vector&lt; Catalog_info * &gt; [protected], std::vector&lt; _CharT &gt; [protected], std::vector&lt; _StringT &gt; [protected], std::vector&lt; _CharClassT &gt; [protected], std::vector&lt; size_t &gt; [protected], std::vector&lt; __diff_type &gt; [protected], std::vector&lt; double &gt; [protected], std::vector&lt; _Cmpt &gt; [protected], std::vector&lt; _RealType &gt; [protected], std::vector&lt; int &gt; [protected], std::vector&lt; result_type &gt; [protected], std::vector&lt; bool, _Alloc &gt; [protected], and std::vector&lt; _Tp, _Alloc &gt; [protected].</p><h3>Public Types</h3><pre><code>typedef __gnu_cxx::__alloc_traits&lt; _Alloc &gt;::template rebind&lt; _Tp &gt;::other _Tp_alloc_type
typedef _Alloc allocator_type
typedef __gnu_cxx::__alloc_traits&lt; _Tp_alloc_type &gt;::pointer pointer</code></pre><h3>Public Member Functions</h3><p>_Vector_base (_Tp_alloc_type &amp;&amp;__a) noexcept _Vector_base (_Vector_base &amp;&amp;)=default _Vector_base (_Vector_base &amp;&amp;__x, const allocator_type &amp;__a) _Vector_base (const allocator_type &amp;__a) noexcept _Vector_base (const allocator_type &amp;__a, _Vector_base &amp;&amp;__x) _Vector_base (size_t __n) _Vector_base (size_t __n, const allocator_type &amp;__a) pointer _M_allocate (size_t __n) void _M_deallocate (pointer __p, size_t __n) const _Tp_alloc_type &amp; _M_get_Tp_allocator () const noexcept _Tp_alloc_type &amp; _M_get_Tp_allocator () noexcept allocator_type get_allocator () const noexcept</p><h3>Public Attributes</h3><p>_Vector_impl _M_impl</p><h3>Protected Member Functions</h3><pre><code>void _M_create_storage (size_t __n)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt;</h3>
<p>struct std::_Vector_base&lt; _Tp, _Alloc &gt;&quot;See bits/stl_deque.h's _Deque_base for an explanation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
