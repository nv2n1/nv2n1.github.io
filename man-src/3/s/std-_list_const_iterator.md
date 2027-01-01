---
title: "std::_List_const_iterator(3)"
name: "std-_list_const_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_list_const_iterator/"
description: "std::_List_const_iterator< _Tp > – A list::const_iterator."
---

<p>std::_List_const_iterator&lt; _Tp &gt; – A list::const_iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_list.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef const _List_node&lt; _Tp &gt; _Node
typedef _List_const_iterator&lt; _Tp &gt; _Self
typedef ptrdiff_t difference_type
typedef _List_iterator&lt; _Tp &gt; iterator
typedef std::bidirectional_iterator_tag iterator_category
typedef const _Tp * pointer
typedef const _Tp &amp; reference
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>_List_const_iterator (const __detail::_List_node_base *__x) noexcept _List_const_iterator (const iterator &amp;__x) noexcept iterator _M_const_cast () const noexcept reference operator* () const noexcept _Self &amp; operator++ () noexcept _Self operator++ (int) noexcept _Self &amp; operator-- () noexcept _Self operator-- (int) noexcept pointer operator-&gt; () const noexcept</p><h3>Public Attributes</h3><p>const __detail::_List_node_base * _M_node</p><h3>Friends</h3><p>bool operator!= (const _Self &amp;__x, const _Self &amp;__y) noexcept bool operator== (const _Self &amp;__x, const _Self &amp;__y) noexcept</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::_List_const_iterator&lt; _Tp &gt;&quot;A list::const_iterator.</p>
<p>All the functions are op overloads.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
