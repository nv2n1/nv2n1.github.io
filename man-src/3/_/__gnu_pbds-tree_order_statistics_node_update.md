---
title: "__gnu_pbds::tree_order_statistics_node_update(3)"
name: "__gnu_pbds-tree_order_statistics_node_update"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-tree_order_statistics_node_update/"
description: "__gnu_pbds::tree_order_statistics_node_update< Node_CItr, Node_Itr, Cmp_Fn, _Alloc > – Functor updating ranks of entrees."
---

<p>__gnu_pbds::tree_order_statistics_node_update&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt; – Functor updating ranks of entrees.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tree_policy.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::branch_policy&lt; Node_CItr, Node_Itr, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef _Alloc allocator_type
typedef Cmp_Fn cmp_fn
typedef node_const_iterator::value_type const_iterator
typedef node_iterator::value_type iterator
typedef base_type::key_const_reference key_const_reference
typedef base_type::key_type key_type
typedef size_type metadata_type
typedef Node_CItr node_const_iterator
typedef Node_Itr node_iterator
typedef allocator_type::size_type size_type</code></pre><h3>Public Member Functions</h3><p>iterator find_by_order (size_type) Finds an entry by __order. Returns an iterator to the entry with the __order order, or an iterator to the container object's end if order is at least the size of the container object. const_iterator find_by_order (size_type) const Finds an entry by __order. Returns a const_iterator to the entry with the __order order, or a const_iterator to the container object's end if order is at least the size of the container object. size_type order_of_key (key_const_reference) const Returns the order of a key within a sequence. For exapmle, if r_key is the smallest key, this method will return 0; if r_key is a key between the smallest and next key, this method will return 1; if r_key is a key larger than the largest key, this method will return the size of r_c.</p><h3>Protected Member Functions</h3><p>void operator() (node_iterator, node_const_iterator) const Updates the rank of a node through a node_iterator node_it; end_nd_it is the end node iterator.</p><h2>Detailed Description</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename Cmp_Fn, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::tree_order_statistics_node_update&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;&quot;Functor updating ranks of entrees.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename Cmp_Fn, typename _Alloc&gt; <b>tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::iterator <b>__gnu_pbds::tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::find_by_order (size_type order) [inline]</h3>
<p>Finds an entry by __order. Returns an iterator to the entry with the __order order, or an iterator to the container object's end if order is at least the size of the container object.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename Cmp_Fn, typename _Alloc&gt; <b>tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::const_iterator <b>__gnu_pbds::tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::find_by_order (size_type order) const [inline]</h3>
<p>Finds an entry by __order. Returns a const_iterator to the entry with the __order order, or a const_iterator to the container object's end if order is at least the size of the container object.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename Cmp_Fn, typename _Alloc&gt; void <b>__gnu_pbds::tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::operator() (node_iterator node_it, node_const_iterator end_nd_it) const [inline], [protected]</h3>
<p>Updates the rank of a node through a node_iterator node_it; end_nd_it is the end node iterator.</p> <h3>template&lt;typename Node_CItr, typename Node_Itr, typename Cmp_Fn, typename _Alloc&gt; <b>tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::size_type <b>__gnu_pbds::tree_order_statistics_node_update</b>&lt; Node_CItr, Node_Itr, Cmp_Fn, _Alloc &gt;::order_of_key (key_const_reference r_key) const [inline]</h3>
<p>Returns the order of a key within a sequence. For exapmle, if r_key is the smallest key, this method will return 0; if r_key is a key between the smallest and next key, this method will return 1; if r_key is a key larger than the largest key, this method will return the size of r_c.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
