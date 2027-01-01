---
title: "__gnu_pbds::detail::bin_search_tree_traits(3)"
name: "__gnu_pbds-detail-bin_search_tree_traits"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-bin_search_tree_traits/"
description: "__gnu_pbds::detail::bin_search_tree_traits< Key, Mapped, Cmp_Fn, Node_Update, Node, _Alloc > – Binary search tree traits, primary template."
---

<p>__gnu_pbds::detail::bin_search_tree_traits&lt; Key, Mapped, Cmp_Fn, Node_Update, Node, _Alloc &gt; – Binary search tree traits, primary template.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;traits.hpp&gt;</code></pre><h3>Public Types</h3><pre><code>typedef bin_search_tree_const_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, false, _Alloc &gt; const_reverse_iterator
typedef Node node
typedef bin_search_tree_const_node_it_&lt; Node, point_const_iterator, point_iterator, _Alloc &gt; node_const_iterator
This is an iterator to an iterator: it iterates over nodes, and de-referencing it returns one of the tree's iterators. typedef bin_search_tree_node_it_&lt; Node, point_const_iterator, point_iterator, _Alloc &gt; node_iterator
typedef Node_Update&lt; node_const_iterator, node_iterator, Cmp_Fn, _Alloc &gt; node_update
typedef __gnu_pbds::null_node_update&lt; node_const_iterator, node_iterator, Cmp_Fn, _Alloc &gt; * null_node_update_pointer
typedef bin_search_tree_const_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, true, _Alloc &gt; point_const_iterator
typedef bin_search_tree_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, true, _Alloc &gt; point_iterator
typedef bin_search_tree_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, false, _Alloc &gt; reverse_iterator</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Key, typename Mapped, class Cmp_Fn, template&lt; typename Node_CItr, class Node_Itr, class _Cmp_Fn, typename _Alloc &gt; class Node_Update, class Node, typename _Alloc&gt;</h3>
<p>struct __gnu_pbds::detail::bin_search_tree_traits&lt; Key, Mapped, Cmp_Fn, Node_Update, Node, _Alloc &gt;&quot;Binary search tree traits, primary template.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Key, typename Mapped, class Cmp_Fn, template&lt; typename Node_CItr, class Node_Itr, class _Cmp_Fn, typename _Alloc &gt; class Node_Update, class Node, typename _Alloc&gt; typedef <b>bin_search_tree_const_node_it_</b>&lt; Node, point_const_iterator, point_iterator, _Alloc&gt; <b>__gnu_pbds::detail::bin_search_tree_traits</b>&lt; Key, Mapped, Cmp_Fn, Node_Update, Node, _Alloc &gt;::node_const_iterator</h3>
<p>This is an iterator to an iterator: it iterates over nodes, and de-referencing it returns one of the tree's iterators.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
