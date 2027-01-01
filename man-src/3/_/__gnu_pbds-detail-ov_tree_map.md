---
title: "__gnu_pbds::detail::ov_tree_map(3)"
name: "__gnu_pbds-detail-ov_tree_map"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-ov_tree_map/"
description: "__gnu_pbds::detail::ov_tree_map< Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc > – Ordered-vector tree associative-container."
---

<p>__gnu_pbds::detail::ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; – Ordered-vector tree associative-container.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ov_tree_map_.hpp&gt;</code></pre><p>Inherits .</p><h3>Classes</h3><p>class cond_dtor Conditional destructor.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef std::pair&lt; size_type, size_type &gt; comp_hash
typedef point_const_iterator const_iterator
typedef traits_base::const_pointer const_pointer
typedef traits_base::const_reference const_reference
typedef ov_tree_tag container_category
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
typedef traits_type::node_update node_update
typedef const_pointer point_const_iterator
typedef pointer point_iterator
typedef traits_base::pointer pointer
typedef traits_base::reference reference
typedef _Alloc::size_type size_type
typedef integral_constant&lt; int, Store_Hash &gt; store_extra
typedef stored_data&lt; value_type, size_type, Store_Hash &gt; stored_data_type
typedef traits_base::value_type value_type</code></pre><h3>Public Member Functions</h3><p>ov_tree_map (const Cmp_Fn &amp;) ov_tree_map (const Cmp_Fn &amp;, const node_update &amp;) ov_tree_map (const ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) iterator begin () const_iterator begin () const void clear () template&lt;typename It&gt; void copy_from_range (It, It) bool empty () const iterator end () const_iterator end () const iterator erase (iterator it) bool erase (key_const_reference) template&lt;typename Pred&gt; size_type erase_if (Pred) point_iterator find (key_const_reference r_key) point_const_iterator find (key_const_reference r_key) const Cmp_Fn &amp; get_cmp_fn () const Cmp_Fn &amp; get_cmp_fn () const std::pair&lt; point_iterator, bool &gt; insert (const_reference r_value) void join (ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator lower_bound (key_const_reference r_key) point_const_iterator lower_bound (key_const_reference r_key) const size_type max_size () const node_iterator node_begin () Returns a node_iterator corresponding to the node at the root of the tree. node_const_iterator node_begin () const Returns a const node_iterator corresponding to the node at the root of the tree. node_iterator node_end () Returns a node_iterator corresponding to a node just after a leaf of the tree. node_const_iterator node_end () const Returns a const node_iterator corresponding to a node just after a leaf of the tree. mapped_reference operator[] (key_const_reference r_key) size_type size () const void split (key_const_reference, ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) void swap (ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt; &amp;) point_iterator upper_bound (key_const_reference r_key) point_const_iterator upper_bound (key_const_reference r_key) const</p><h3>Public Attributes</h3><p>no_throw_indicator m_no_throw_copies_indicator store_extra m_store_extra_indicator</p><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;&quot;Ordered-vector tree associative-container.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_iterator <b>__gnu_pbds::detail::ov_tree_map</b>&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_begin () [inline]</h3>
<p>Returns a node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_const_iterator <b>__gnu_pbds::detail::ov_tree_map</b>&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_begin () const [inline]</h3>
<p>Returns a const node_iterator corresponding to the node at the root of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_iterator <b>__gnu_pbds::detail::ov_tree_map</b>&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_end () [inline]</h3>
<p>Returns a node_iterator corresponding to a node just after a leaf of the tree.</p> <h3>template&lt;typename Key, typename Mapped, typename Cmp_Fn, typename Node_And_It_Traits, typename _Alloc&gt; ov_tree_map&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_const_iterator <b>__gnu_pbds::detail::ov_tree_map</b>&lt; Key, Mapped, Cmp_Fn, Node_And_It_Traits, _Alloc &gt;::node_end () const [inline]</h3>
<p>Returns a const node_iterator corresponding to a node just after a leaf of the tree.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
