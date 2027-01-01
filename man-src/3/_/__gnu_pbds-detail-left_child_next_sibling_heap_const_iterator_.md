---
title: "__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_(3)"
name: "__gnu_pbds-detail-left_child_next_sibling_heap_const_iterator_"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-detail-left_child_next_sibling_heap_const_iterator_/"
description: "__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_< Node, _Alloc > – Const point-type iterator."
---

<p>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; – Const point-type iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;const_iterator.hpp&gt;</code></pre><p>Inherits __gnu_pbds::detail::left_child_next_sibling_heap_node_point_const_iterator_&lt; Node, _Alloc &gt;.</p><h3>Public Types</h3><pre><code>typedef base_type::const_pointer const_pointer
Iterator's const pointer type. typedef base_type::const_reference const_reference
Iterator's const reference type. typedef _Alloc::difference_type difference_type
Difference type. typedef std::forward_iterator_tag iterator_category
Category. typedef base_type::pointer pointer
Iterator's pointer type. typedef base_type::reference reference
Iterator's reference type. typedef base_type::value_type value_type
Iterator's value type.</code></pre><h3>Public Member Functions</h3><p>left_child_next_sibling_heap_const_iterator_ () Default constructor. left_child_next_sibling_heap_const_iterator_ (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp;other) Copy constructor. left_child_next_sibling_heap_const_iterator_ (node_pointer p_nd) bool operator!= (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp;other) const Compares content (negatively) to a different iterator object. bool operator!= (const left_child_next_sibling_heap_node_point_const_iterator_&lt; Node, _Alloc &gt; &amp;other) const Compares content (negatively) to a different iterator object. const_reference operator* () const Access. left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp; operator++ () left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; operator++ (int) const_pointer operator-&gt; () const Access. bool operator== (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp;other) const Compares content to a different iterator object. bool operator== (const left_child_next_sibling_heap_node_point_const_iterator_&lt; Node, _Alloc &gt; &amp;other) const Compares content to a different iterator object.</p><h3>Public Attributes</h3><p>node_pointer m_p_nd</p><h2>Detailed Description</h2> <h3>template&lt;typename Node, typename _Alloc&gt;</h3>
<p>class __gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt;&quot;Const point-type iterator.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>base_type::const_pointer</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::const_pointer</h3>
<p>Iterator's const pointer type.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>base_type::const_reference</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::const_reference</h3>
<p>Iterator's const reference type.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef _Alloc::difference_type <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::difference_type</h3>
<p>Difference type.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>std::forward_iterator_tag</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::iterator_category</h3>
<p>Category.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>base_type::pointer</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::pointer</h3>
<p>Iterator's pointer type.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>base_type::reference</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::reference</h3>
<p>Iterator's reference type.</p> <h3>template&lt;typename Node, typename _Alloc&gt; typedef <b>base_type::value_type</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::value_type</h3>
<p>Iterator's value type.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename Node, typename _Alloc&gt; <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::left_child_next_sibling_heap_const_iterator_ () [inline]</h3>
<p>Default constructor.</p> <h3>template&lt;typename Node, typename _Alloc&gt; <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::left_child_next_sibling_heap_const_iterator_ (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp; other) [inline]</h3>
<p>Copy constructor.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename Node, typename _Alloc&gt; bool <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::operator!= (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares content (negatively) to a different iterator object.</p> <h3>template&lt;typename Node, typename _Alloc&gt; bool <b>__gnu_pbds::detail::left_child_next_sibling_heap_node_point_const_iterator_</b>&lt; Node, _Alloc &gt;::operator!= (const left_child_next_sibling_heap_node_point_const_iterator_&lt; Node, _Alloc &gt; &amp; other) const [inline], [inherited]</h3>
<p>Compares content (negatively) to a different iterator object.</p> <h3>template&lt;typename Node, typename _Alloc&gt; <b>const_reference</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_node_point_const_iterator_</b>&lt; Node, _Alloc &gt;::operator* () const [inline], [inherited]</h3>
<p>Access.</p> <h3>template&lt;typename Node, typename _Alloc&gt; <b>const_pointer</b> <b>__gnu_pbds::detail::left_child_next_sibling_heap_node_point_const_iterator_</b>&lt; Node, _Alloc &gt;::operator-&gt; () const [inline], [inherited]</h3>
<p>Access.</p> <h3>template&lt;typename Node, typename _Alloc&gt; bool <b>__gnu_pbds::detail::left_child_next_sibling_heap_const_iterator_</b>&lt; Node, _Alloc &gt;::operator== (const left_child_next_sibling_heap_const_iterator_&lt; Node, _Alloc &gt; &amp; other) const [inline]</h3>
<p>Compares content to a different iterator object.</p> <h3>template&lt;typename Node, typename _Alloc&gt; bool <b>__gnu_pbds::detail::left_child_next_sibling_heap_node_point_const_iterator_</b>&lt; Node, _Alloc &gt;::operator== (const left_child_next_sibling_heap_node_point_const_iterator_&lt; Node, _Alloc &gt; &amp; other) const [inline], [inherited]</h3>
<p>Compares content to a different iterator object.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
