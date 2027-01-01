---
title: "std::_Fwd_list_iterator(3)"
name: "std-_fwd_list_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_fwd_list_iterator/"
description: "std::_Fwd_list_iterator< _Tp > – A forward_list::iterator."
---

<p>std::_Fwd_list_iterator&lt; _Tp &gt; – A forward_list::iterator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;forward_list.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Fwd_list_node&lt; _Tp &gt; _Node
typedef _Fwd_list_iterator&lt; _Tp &gt; _Self
typedef ptrdiff_t difference_type
typedef std::forward_iterator_tag iterator_category
typedef _Tp * pointer
typedef _Tp &amp; reference
typedef _Tp value_type</code></pre><h3>Public Member Functions</h3><p>_Fwd_list_iterator (_Fwd_list_node_base *__n) noexcept _Self _M_next () const noexcept reference operator* () const noexcept _Self &amp; operator++ () noexcept _Self operator++ (int) noexcept pointer operator-&gt; () const noexcept</p><h3>Public Attributes</h3><p>_Fwd_list_node_base * _M_node</p><h3>Friends</h3><p>bool operator!= (const _Self &amp;__x, const _Self &amp;__y) noexcept Forward list iterator inequality comparison. bool operator== (const _Self &amp;__x, const _Self &amp;__y) noexcept Forward list iterator equality comparison.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::_Fwd_list_iterator&lt; _Tp &gt;&quot;A forward_list::iterator.</p>
<p>All the functions are op overloads.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Tp&gt; bool operator!= (const _Self &amp; __x, const _Self &amp; __y) [friend]</h3>
<p>Forward list iterator inequality comparison.</p> <h3>template&lt;typename _Tp&gt; bool operator== (const _Self &amp; __x, const _Self &amp; __y) [friend]</h3>
<p>Forward list iterator equality comparison.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
