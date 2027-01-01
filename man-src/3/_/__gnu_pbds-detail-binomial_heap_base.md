---
title: "__gnu_pbds::detail::binomial_heap_base(3)"
name: "__gnu_pbds-detail-binomial_heap_base"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-binomial_heap_base/"
description: "__gnu_pbds::detail::binomial_heap_base< Value_Type, Cmp_Fn, _Alloc > – Base class for binomial heap."
---

<p>__gnu_pbds::detail::binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt; – Base class for binomial heap.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;binomial_heap_base_.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::left_child_next_sibling_heap&lt; Value_Type, Cmp_Fn, _Alloc::size_type, _Alloc &gt;.</p><p>Inherited by __gnu_pbds::detail::binomial_heap&lt; _VTp, Cmp_Fn, _Alloc &gt;, __gnu_pbds::detail::rc_binomial_heap&lt; _VTp, Cmp_Fn, _Alloc &gt;, __gnu_pbds::detail::binomial_heap&lt; Value_Type, Cmp_Fn, _Alloc &gt;, and __gnu_pbds::detail::rc_binomial_heap&lt; Value_Type, Cmp_Fn, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef base_type::const_iterator const_iterator
typedef __rebind_v::const_pointer const_pointer
typedef __rebind_v::const_reference const_reference
typedef _Alloc::difference_type difference_type
typedef base_type::iterator iterator
typedef base_type::point_const_iterator point_const_iterator
typedef base_type::point_iterator point_iterator
typedef __rebind_v::pointer pointer
typedef __rebind_v::reference reference
typedef _Alloc::size_type size_type
typedef Value_Type value_type</code></pre><h3>Public Member Functions</h3><p>iterator begin () void clear () bool empty () const iterator end () void erase (point_iterator) template&lt;typename Pred&gt; size_type erase_if (Pred) Cmp_Fn &amp; get_cmp_fn () void join (binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt; &amp;) size_type max_size () const void modify (point_iterator, const_reference) void pop () point_iterator push (const_reference) size_type size () const template&lt;typename Pred&gt; void split (Pred, binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt; &amp;) void swap (left_child_next_sibling_heap&lt; Value_Type, Cmp_Fn, _Alloc::size_type, _Alloc &gt; &amp;) const_reference top () const</p><h3>Protected Types</h3><pre><code>typedef base_type::node node
typedef alloc_traits::allocator_type node_allocator
typedef base_type::node_const_pointer node_const_pointer
typedef _Alloc::size_type node_metadata
typedef base_type::node_pointer node_pointer
typedef std::pair&lt; node_pointer, node_pointer &gt; node_pointer_pair</code></pre><h3>Protected Member Functions</h3><pre><code>binomial_heap_base (const binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt; &amp;)
binomial_heap_base (const Cmp_Fn &amp;)
void actual_erase_node (node_pointer)
void bubble_to_top (node_pointer)
void clear_imp (node_pointer)
template&lt;typename It&gt; void copy_from_range (It, It)
void find_max ()
node_pointer get_new_node_for_insert (const_reference)
node_pointer prune (Pred)
void swap (binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt; &amp;)
void swap_with_parent (node_pointer, node_pointer)
void to_linked_list ()
void value_swap (left_child_next_sibling_heap &amp;)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static void make_child_of (node_pointer, node_pointer)
static node_pointer parent (node_pointer)</code></pre><h3>Protected Attributes</h3><p>node_pointer m_p_max node_pointer m_p_root size_type m_size</p><h2>Detailed Description</h2> <h3>template&lt;typename Value_Type, typename Cmp_Fn, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::binomial_heap_base&lt; Value_Type, Cmp_Fn, _Alloc &gt;&quot;Base class for binomial heap.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
