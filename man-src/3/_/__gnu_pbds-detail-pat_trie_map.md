---
title: "__gnu_pbds::detail::pat_trie_map(3)"
name: "__gnu_pbds-detail-pat_trie_map"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-pat_trie_map/"
description: "__gnu_pbds::detail::pat_trie_map< Key, Mapped, Node_And_It_Traits, _Alloc > – PATRICIA trie."
---

<p>__gnu_pbds::detail::pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; – PATRICIA trie.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pat_trie_.hpp&gt;</code></pre><p>Inherits , and .</p><h3>Public Types</h3><pre><code>typedef traits_type::access_traits access_traits
typedef _Alloc allocator_type
typedef std::pair&lt; size_type, size_type &gt; comp_hash
typedef point_const_iterator const_iterator
typedef traits_base::const_pointer const_pointer
typedef traits_base::const_reference const_reference
typedef traits_type::const_reverse_iterator const_reverse_iterator
typedef pat_trie_tag container_category
typedef _Alloc::difference_type difference_type
typedef point_iterator iterator
typedef traits_base::key_const_pointer key_const_pointer
typedef traits_base::key_const_reference key_const_reference
typedef traits_base::key_pointer key_pointer
typedef traits_base::key_reference key_reference
typedef traits_base::key_type key_type
typedef traits_base::mapped_const_pointer mapped_const_pointer
typedef traits_base::mapped_const_reference mapped_const_reference
typedef traits_base::mapped_pointer mapped_pointer
typedef traits_base::mapped_reference mapped_reference
typedef traits_base::mapped_type mapped_type
typedef __nothrowcopy::indicator no_throw_indicator
typedef traits_type::node_const_iterator node_const_iterator
typedef traits_type::node_iterator node_iterator
enum node_type { i_node, leaf_node, head_node }
Three types of nodes. typedef traits_type::node_update node_update
typedef traits_type::const_iterator point_const_iterator
typedef traits_type::iterator point_iterator
typedef traits_base::pointer pointer
typedef traits_base::reference reference
typedef traits_type::reverse_iterator reverse_iterator
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef traits_base::value_type value_type</code></pre><h3>Public Member Functions</h3><p>pat_trie_map (const access_traits &amp;) pat_trie_map (const pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; &amp;) iterator begin () const_iterator begin () const void clear () bool empty () const iterator end () const_iterator end () const const_iterator erase (const_iterator) const_reverse_iterator erase (const_reverse_iterator) iterator erase (iterator) bool erase (key_const_reference) reverse_iterator erase (reverse_iterator) template&lt;typename Pred&gt; size_type erase_if (Pred) point_iterator find (key_const_reference) point_const_iterator find (key_const_reference) const access_traits &amp; get_access_traits () const access_traits &amp; get_access_traits () const node_update &amp; get_node_update () const node_update &amp; get_node_update () const std::pair&lt; point_iterator, bool &gt; insert (const_reference) void join (pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator lower_bound (key_const_reference) point_const_iterator lower_bound (key_const_reference) const size_type max_size () const node_iterator node_begin () Returns a node_iterator corresponding to the node at the root of the tree. node_const_iterator node_begin () const Returns a const node_iterator corresponding to the node at the root of the tree. node_iterator node_end () Returns a node_iterator corresponding to a node just after a leaf of the tree. node_const_iterator node_end () const Returns a const node_iterator corresponding to a node just after a leaf of the tree. mapped_reference operator[] (key_const_reference r_key) reverse_iterator rbegin () const_reverse_iterator rbegin () const reverse_iterator rend () const_reverse_iterator rend () const size_type size () const void split (key_const_reference, pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; &amp;) void swap (pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator upper_bound (key_const_reference) point_const_iterator upper_bound (key_const_reference) const</p><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h3>Protected Member Functions</h3><pre><code>template&lt;typename It&gt; void copy_from_range (It, It)
node_pointer recursive_copy_node (node_const_pointer)
void value_swap (pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt; &amp;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Node_And_It_Traits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;&quot;PATRICIA trie.</p>
<p>This implementation loosely borrows ideas from: 1) Fast Mergeable Integer Maps, Okasaki, Gill 1998 2) Ptset: Sets of integers implemented as Patricia trees, Jean-Christophe Filliatr, 2000</p> <h2>Member Enumeration Documentation</h2> <h3>enum <b>__gnu_pbds::detail::pat_trie_base::node_type</b> [inherited]</h3>
<p>Three types of nodes. i_node is used by _Inode, leaf_node by _Leaf, and head_node by _Head.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Node_And_It_Traits, typename _Alloc&gt; pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_iterator <b>__gnu_pbds::detail::pat_trie_map</b>&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_begin () [inline]</h3>
<p>Returns a node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Node_And_It_Traits, typename _Alloc&gt; pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_const_iterator <b>__gnu_pbds::detail::pat_trie_map</b>&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_begin () const [inline]</h3>
<p>Returns a const node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Node_And_It_Traits, typename _Alloc&gt; pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_iterator <b>__gnu_pbds::detail::pat_trie_map</b>&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_end () [inline]</h3>
<p>Returns a node_iterator corresponding to a node just after a leaf of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Node_And_It_Traits, typename _Alloc&gt; pat_trie_map&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_const_iterator <b>__gnu_pbds::detail::pat_trie_map</b>&lt; Key, Mapped, Node_And_It_Traits, _Alloc &gt;::node_end () const [inline]</h3>
<p>Returns a const node_iterator corresponding to a node just after a leaf of the tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
