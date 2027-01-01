---
title: "std::_Deque_base(3)"
name: "std-_deque_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_deque_base/"
description: "std::_Deque_base< _Tp, _Alloc >"
---

<p>std::_Deque_base&lt; _Tp, _Alloc &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_deque.h&gt;</code></pre><p>Inherited by std::deque&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt; [protected], and std::deque&lt; _Tp, _Alloc &gt; [protected].</p><h3>Protected Types</h3><pre><code>enum { _S_initial_map_size }
typedef __gnu_cxx::__alloc_traits&lt; _Tp_alloc_type &gt; _Alloc_traits
typedef __gnu_cxx::__alloc_traits&lt; _Map_alloc_type &gt; _Map_alloc_traits
typedef _Alloc_traits::template rebind&lt; _Ptr &gt;::other _Map_alloc_type
typedef iterator::_Map_pointer _Map_pointer
typedef _Alloc_traits::pointer _Ptr
typedef _Alloc_traits::const_pointer _Ptr_const
typedef __gnu_cxx::__alloc_traits&lt; _Alloc &gt;::template rebind&lt; _Tp &gt;::other _Tp_alloc_type
typedef _Alloc allocator_type
typedef _Deque_iterator&lt; _Tp, const _Tp &amp;, _Ptr_const &gt; const_iterator
typedef _Deque_iterator&lt; _Tp, _Tp &amp;, _Ptr &gt; iterator</code></pre><h3>Protected Member Functions</h3><p>_Deque_base (_Deque_base &amp;&amp;__x) _Deque_base (_Deque_base &amp;&amp;__x, const allocator_type &amp;__a) _Deque_base (_Deque_base &amp;&amp;__x, const allocator_type &amp;__a, size_t __n) _Deque_base (const allocator_type &amp;__a) _Deque_base (const allocator_type &amp;__a, size_t __num_elements) _Deque_base (size_t __num_elements) _Map_pointer _M_allocate_map (size_t __n) _Ptr _M_allocate_node () void _M_create_nodes (_Map_pointer __nstart, _Map_pointer __nfinish) void _M_deallocate_map (_Map_pointer __p, size_t __n) noexcept void _M_deallocate_node (_Ptr __p) noexcept void _M_destroy_nodes (_Map_pointer __nstart, _Map_pointer __nfinish) noexcept _Map_alloc_type _M_get_map_allocator () const noexcept const _Tp_alloc_type &amp; _M_get_Tp_allocator () const noexcept _Tp_alloc_type &amp; _M_get_Tp_allocator () noexcept void _M_initialize_map (size_t) Layout storage. allocator_type get_allocator () const noexcept</p><h3>Protected Attributes</h3><p>_Deque_impl _M_impl</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt;</h3>
<p>class std::_Deque_base&lt; _Tp, _Alloc &gt;&quot;Deque base class. This class provides the unified face for deque's allocation. This class's constructor and destructor allocate and deallocate (but do not initialize) storage. This makes exception safety easier.</p>

<p>Nothing in this class ever constructs or destroys an actual Tp element. (Deque handles that itself.) Only/All memory management is performed here.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt; void <b>std::_Deque_base</b>&lt; _Tp, _Alloc &gt;::_M_initialize_map (size_t __num_elements) [protected]</h3>
<p>Layout storage.</p>
<p><b>Parameters</b></p>
<p><i>__num_elements</i> The count of T's for which to allocate space at first.</p>
<p><b>Returns</b></p>
<p>Nothing.</p>
<p>The initial underlying memory layout is a bit complicated...</p>
<p>References <b>std::max()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
