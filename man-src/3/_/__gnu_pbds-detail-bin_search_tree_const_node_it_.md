---
title: "__gnu_pbds::detail::bin_search_tree_const_node_it_(3)"
name: "__gnu_pbds-detail-bin_search_tree_const_node_it_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-bin_search_tree_const_node_it_/"
description: "__gnu_pbds::detail::bin_search_tree_const_node_it_< Node, Const_Iterator, Iterator, _Alloc > – Const node iterator."
---

<p>__gnu_pbds::detail::bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; – Const node iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;node_iterators.hpp&gt;</code></pre><p>Inherited by __gnu_pbds::detail::bin_search_tree_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef Const_Iterator const_reference
Iterator's __const reference type. typedef trivial_iterator_difference_type difference_type
Difference type. typedef trivial_iterator_tag iterator_category
Category. typedef rebind_traits&lt; _Alloc, metadata_type &gt;::const_reference metadata_const_reference
Const metadata reference type. typedef Node::metadata_type metadata_type
Metadata type. typedef Const_Iterator reference
Iterator's reference type. typedef Const_Iterator value_type
Iterator's value type.</code></pre><h3>Public Member Functions</h3><p>bin_search_tree_const_node_it_ (const node_pointer p_nd=0) bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; get_l_child () const Returns the __const node iterator associated with the left node. metadata_const_reference get_metadata () const Metadata access. bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; get_r_child () const Returns the __const node iterator associated with the right node. bool operator!= (const bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; &amp;other) const Compares (negatively) to a different iterator object. const_reference operator* () const Access. bool operator== (const bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; &amp;other) const Compares to a different iterator object.</p><h3>Public Attributes</h3><p>node_pointer m_p_nd</p><h2>Detailed Description</h2> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt;&quot;Const node iterator.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef Const_Iterator <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::const_reference</h3>
<p>Iterator's __const reference type.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef <b>trivial_iterator_difference_type</b> <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::difference_type</h3>
<p>Difference type.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef <b>trivial_iterator_tag</b> <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::iterator_category</h3>
<p>Category.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef <b>rebind_traits</b>&lt;_Alloc,<b>metadata_type</b>&gt;<b>::const_reference</b> <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::metadata_const_reference</h3>
<p>Const metadata reference type.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef Node::metadata_type <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::metadata_type</h3>
<p>Metadata type.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef Const_Iterator <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::reference</h3>
<p>Iterator's reference type.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; typedef Const_Iterator <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::value_type</h3>
<p>Iterator's value type.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::get_l_child () const [inline]</h3>
<p>Returns the __const node iterator associated with the left node.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; <b>metadata_const_reference</b> <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::get_metadata () const [inline]</h3>
<p>Metadata access.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::get_r_child () const [inline]</h3>
<p>Returns the __const node iterator associated with the right node.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; bool <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::operator!= (const bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares (negatively) to a different iterator object.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; <b>const_reference</b> <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::operator* () const [inline]</h3>
<p>Access.</p> <h3>template&lt;typename Node, class Const_Iterator, class Iterator, typename _Alloc&gt; bool <b>__gnu_pbds::detail::bin_search_tree_const_node_it_</b>&lt; Node, Const_Iterator, Iterator, _Alloc &gt;::operator== (const bin_search_tree_const_node_it_&lt; Node, Const_Iterator, Iterator, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares to a different iterator object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
