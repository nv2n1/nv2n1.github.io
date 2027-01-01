---
title: "__gnu_pbds::detail::bin_search_tree_const_it_(3)"
name: "__gnu_pbds-detail-bin_search_tree_const_it_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-bin_search_tree_const_it_/"
description: "__gnu_pbds::detail::bin_search_tree_const_it_< Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc > – Const iterator."
---

<p>__gnu_pbds::detail::bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; – Const iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;point_iterators.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::bin_search_tree_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, true, _Alloc &gt;, __gnu_pbds::detail::bin_search_tree_it_&lt; typename node_alloc_traits::pointer, typename type_traits::value_type, typename type_traits::pointer, typename type_traits::const_pointer, typename type_traits::reference, typename type_traits::const_reference, false, _Alloc &gt;, and __gnu_pbds::detail::bin_search_tree_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef Const_Pointer const_pointer
typedef Const_Reference const_reference
typedef _Alloc::difference_type difference_type
typedef std::bidirectional_iterator_tag iterator_category
typedef Pointer pointer
typedef Reference reference
typedef Value_Type value_type</code></pre><h3>Public Member Functions</h3><p>bin_search_tree_const_it_ (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, !Is_Forward_Iterator, _Alloc &gt; &amp;other) bin_search_tree_const_it_ (const Node_Pointer p_nd=0) bool operator!= (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, !Is_Forward_Iterator, _Alloc &gt; &amp;other) const bool operator!= (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp;other) const const_reference operator* () const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp; operator++ () bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; operator++ (int) bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp; operator-- () bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; operator-- (int) const_pointer operator-&gt; () const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp; operator= (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, !Is_Forward_Iterator, _Alloc &gt; &amp;other) bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp; operator= (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp;other) bool operator== (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, !Is_Forward_Iterator, _Alloc &gt; &amp;other) const bool operator== (const bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt; &amp;other) const</p><h3>Public Attributes</h3><p>Node_Pointer m_p_nd</p><h3>Protected Member Functions</h3><pre><code>void dec (false_type)
void dec (true_type)
void inc (false_type)
void inc (true_type)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename Node_Pointer, typename Value_Type, typename Pointer, typename Const_Pointer, typename Reference, typename Const_Reference, bool Is_Forward_Iterator, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::bin_search_tree_const_it_&lt; Node_Pointer, Value_Type, Pointer, Const_Pointer, Reference, Const_Reference, Is_Forward_Iterator, _Alloc &gt;&quot;Const iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
