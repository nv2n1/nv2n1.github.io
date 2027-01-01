---
title: "std::_Fwd_list_base(3)"
name: "std-_fwd_list_base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_fwd_list_base/"
description: "std::_Fwd_list_base< _Tp, _Alloc > – Base class for forward_list."
---

<p>std::_Fwd_list_base&lt; _Tp, _Alloc &gt; – Base class for forward_list.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list.h&gt;</code></pre><p>Inherited by std::forward_list&lt; _Tp, polymorphic_allocator&lt; _Tp &gt; &gt; [private], and std::forward_list&lt; _Tp, _Alloc &gt; [private].</p><h3>Public Types</h3><pre><code>typedef _Fwd_list_node&lt; _Tp &gt; _Node
typedef _Fwd_list_const_iterator&lt; _Tp &gt; const_iterator
typedef _Fwd_list_iterator&lt; _Tp &gt; iterator</code></pre><h3>Public Member Functions</h3><p>_Fwd_list_base (_Fwd_list_base &amp;&amp;)=default _Fwd_list_base (_Fwd_list_base &amp;&amp;__lst, _Node_alloc_type &amp;&amp;__a) _Fwd_list_base (_Fwd_list_base &amp;&amp;__lst, _Node_alloc_type &amp;&amp;__a, std::true_type) _Fwd_list_base (_Node_alloc_type &amp;&amp;__a) const _Node_alloc_type &amp; _M_get_Node_allocator () const noexcept _Node_alloc_type &amp; _M_get_Node_allocator () noexcept</p><h3>Protected Types</h3><pre><code>typedef __gnu_cxx::__alloc_traits&lt; _Node_alloc_type &gt; _Node_alloc_traits
typedef __alloc_rebind&lt; _Alloc, _Fwd_list_node&lt; _Tp &gt; &gt; _Node_alloc_type</code></pre><h3>Protected Member Functions</h3><pre><code>template&lt;typename... _Args&gt; _Node * _M_create_node (_Args &amp;&amp;... __args)
_Fwd_list_node_base * _M_erase_after (_Fwd_list_node_base *__pos)
_Fwd_list_node_base * _M_erase_after (_Fwd_list_node_base *__pos, _Fwd_list_node_base *__last)
_Node * _M_get_node ()
template&lt;typename... _Args&gt; _Fwd_list_node_base * _M_insert_after (const_iterator __pos, _Args &amp;&amp;... __args)
void _M_put_node (_Node *__p)</code></pre><h3>Protected Attributes</h3><p>_Fwd_list_impl _M_impl</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _Alloc&gt;</h3>
<p>struct std::_Fwd_list_base&lt; _Tp, _Alloc &gt;&quot;Base class for forward_list.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
