---
title: "__gnu_pbds::detail::left_child_next_sibling_heap(3)"
name: "__gnu_pbds-detail-left_child_next_sibling_heap"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-left_child_next_sibling_heap/"
description: "__gnu_pbds::detail::left_child_next_sibling_heap< Value_Type, Cmp_Fn, Node_Metadata, _Alloc > – Base class for a basic heap."
---

<p>__gnu_pbds::detail::left_child_next_sibling_heap&lt; Value_Type, Cmp_Fn, Node_Metadata, _Alloc &gt; – Base class for a basic heap.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;left_child_next_sibling_heap_.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::pairing_heap&lt; _VTp, Cmp_Fn, _Alloc &gt;, and __gnu_pbds::detail::thin_heap&lt; _VTp, Cmp_Fn, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef left_child_next_sibling_heap_const_iterator_&lt; node, _Alloc &gt; const_iterator
typedef __rebind_v::const_pointer const_pointer
typedef __rebind_v::const_reference const_reference
typedef _Alloc::difference_type difference_type
typedef const_iterator iterator
typedef left_child_next_sibling_heap_node_&lt; Value_Type, Node_Metadata, _Alloc &gt; node
typedef left_child_next_sibling_heap_node_point_const_iterator_&lt; node, _Alloc &gt; point_const_iterator
typedef point_const_iterator point_iterator
typedef __rebind_v::pointer pointer
typedef __rebind_v::reference reference
typedef _Alloc::size_type size_type
typedef Value_Type value_type</code></pre><h3>Public Member Functions</h3><pre><code>left_child_next_sibling_heap (const Cmp_Fn &amp;)
left_child_next_sibling_heap (const left_child_next_sibling_heap &amp;)
iterator begin ()
const_iterator begin () const
void clear ()
bool empty () const
iterator end ()
const_iterator end () const
Cmp_Fn &amp; get_cmp_fn ()
const Cmp_Fn &amp; get_cmp_fn () const
size_type max_size () const
size_type size () const
void swap (left_child_next_sibling_heap&lt; Value_Type, Cmp_Fn, Node_Metadata, _Alloc &gt; &amp;)</code></pre><h3>Protected Types</h3><pre><code>typedef alloc_traits::allocator_type node_allocator
typedef alloc_traits::const_pointer node_const_pointer
typedef Node_Metadata node_metadata
typedef alloc_traits::pointer node_pointer
typedef std::pair&lt; node_pointer, node_pointer &gt; node_pointer_pair</code></pre><h3>Protected Member Functions</h3><pre><code>void actual_erase_node (node_pointer)
void bubble_to_top (node_pointer)
void clear_imp (node_pointer)
node_pointer get_new_node_for_insert (const_reference)
template&lt;typename Pred&gt; node_pointer prune (Pred)
void swap_with_parent (node_pointer, node_pointer)
void to_linked_list ()
void value_swap (left_child_next_sibling_heap &amp;)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static void make_child_of (node_pointer, node_pointer)
static node_pointer parent (node_pointer)</code></pre><h3>Protected Attributes</h3><p>node_pointer m_p_root size_type m_size</p><h2>Detailed Description</h2> <h3>template&lt;typename Value_Type, typename Cmp_Fn, typename Node_Metadata, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::left_child_next_sibling_heap&lt; Value_Type, Cmp_Fn, Node_Metadata, _Alloc &gt;&quot;Base class for a basic heap.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
