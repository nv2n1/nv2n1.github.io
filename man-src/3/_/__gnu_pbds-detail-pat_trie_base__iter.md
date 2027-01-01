---
title: "__gnu_pbds::detail::pat_trie_base__Iter(3)"
name: "__gnu_pbds-detail-pat_trie_base__iter"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_base__iter/"
description: "__gnu_pbds::detail::pat_trie_base::_Iter< Node, Leaf, Head, Inode, Is_Forward_Iterator > – Iterator."
---

<p>__gnu_pbds::detail::pat_trie_base::_Iter&lt; Node, Leaf, Head, Inode, Is_Forward_Iterator &gt; – Iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_base.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::pat_trie_base::_CIter&lt; Node, Leaf, Head, Inode, Is_Forward_Iterator &gt;.</p><h3>Public Types</h3><pre><code>typedef allocator_type _Alloc
typedef base_type::allocator_type allocator_type
typedef _CIter&lt; Node, Leaf, Head, Inode, Is_Forward_Iterator &gt; base_type
typedef type_traits::const_pointer const_pointer
typedef type_traits::const_reference const_reference
typedef allocator_type::difference_type difference_type
typedef base_type::head_pointer head_pointer
typedef Inode::iterator inode_iterator
typedef base_type::inode_pointer inode_pointer
typedef std::bidirectional_iterator_tag iterator_category
typedef base_type::leaf_const_pointer leaf_const_pointer
typedef base_type::leaf_pointer leaf_pointer
typedef base_type::node_pointer node_pointer
typedef type_traits::pointer pointer
typedef type_traits::reference reference
typedef base_type::type_traits type_traits
typedef type_traits::value_type value_type</code></pre><h3>Public Member Functions</h3><p>_Iter (const _Iter&lt; Node, Leaf, Head, Inode, !Is_Forward_Iterator &gt; &amp;other) _Iter (node_pointer p_nd=0) bool operator!= (const _CIter &amp;other) const bool operator!= (const _CIter&lt; Node, Leaf, Head, Inode, !Is_Forward_Iterator &gt; &amp;other) const reference operator* () const _Iter &amp; operator++ () _Iter operator++ (int) _Iter &amp; operator-- () _Iter operator-- (int) pointer operator-&gt; () const _Iter &amp; operator= (const _Iter &amp;other) _Iter &amp; operator= (const _Iter&lt; Node, Leaf, Head, Inode, !Is_Forward_Iterator &gt; &amp;other) bool operator== (const _CIter &amp;other) const bool operator== (const _CIter&lt; Node, Leaf, Head, Inode, !Is_Forward_Iterator &gt; &amp;other) const</p><h3>Public Attributes</h3><p>node_pointer m_p_nd</p><h3>Protected Member Functions</h3><pre><code>void dec (false_type)
void dec (true_type)
void inc (false_type)
void inc (true_type)</code></pre><h3>Static Protected Member Functions</h3><pre><code>static node_pointer get_larger_sibling (node_pointer p_nd)
static node_pointer get_smaller_sibling (node_pointer p_nd)
static leaf_pointer leftmost_descendant (node_pointer p_nd)
static leaf_pointer rightmost_descendant (node_pointer p_nd)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Node, typename Leaf, typename Head, typename Inode, bool Is_Forward_Iterator&gt;</h3>
<p>class __gnu_pbds::detail::pat_trie_base::_Iter&lt; Node, Leaf, Head, Inode, Is_Forward_Iterator &gt;&quot;Iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
