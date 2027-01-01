---
title: "std::_List_base(3)"
name: "std-_list_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_list_base/"
description: "std::_List_base< _Tp, _Alloc > – See bits/stl_deque.h's _Deque_base for an explanation."
---

<p>std::_List_base&lt; _Tp, _Alloc &gt; – See bits/stl_deque.h's _Deque_base for an explanation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><p>Inherited by std::list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt; [protected], std::list&lt; __inp, __rebind_inp &gt; [protected], and std::list&lt; _Tp, _Alloc &gt; [protected].</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type</code></pre><h3>Public Member Functions</h3><pre><code>_List_base (_List_base &amp;&amp;)=default
_List_base (_List_base &amp;&amp;__x, _Node_alloc_type &amp;&amp;__a)
_List_base (_Node_alloc_type &amp;&amp;__a)
_List_base (_Node_alloc_type &amp;&amp;__a, _List_base &amp;&amp;__x)
_List_base (const _Node_alloc_type &amp;__a) noexcept
void _M_clear () noexcept
const _Node_alloc_type &amp; _M_get_Node_allocator () const noexcept
_Node_alloc_type &amp; _M_get_Node_allocator () noexcept
void _M_init () noexcept
void _M_move_nodes (_List_base &amp;&amp;__x)</code></pre><h3>Protected Types</h3><pre><code>typedef __gnu_cxx::__alloc_traits&lt; _Node_alloc_type &gt; _Node_alloc_traits
typedef _Tp_alloc_traits::template rebind&lt; _List_node&lt; _Tp &gt; &gt;::other _Node_alloc_type
typedef __gnu_cxx::__alloc_traits&lt; _Tp_alloc_type &gt; _Tp_alloc_traits
typedef __gnu_cxx::__alloc_traits&lt; _Alloc &gt;::template rebind&lt; _Tp &gt;::other _Tp_alloc_type</code></pre><h3>Protected Member Functions</h3><pre><code>void _M_dec_size (size_t)
size_t _M_distance (const void *, const void *) const
_Node_alloc_traits::pointer _M_get_node ()
size_t _M_get_size () const
void _M_inc_size (size_t)
size_t _M_node_count () const
void _M_put_node (typename _Node_alloc_traits::pointer __p) noexcept
void _M_set_size (size_t)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static size_t _S_distance (const __detail::_List_node_base *__first, const __detail::_List_node_base *__last)</code></pre><h3>Protected Attributes</h3><p>_List_impl _M_impl</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt;</h3>
<p>class std::_List_base&lt; _Tp, _Alloc &gt;&quot;See bits/stl_deque.h's _Deque_base for an explanation.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
