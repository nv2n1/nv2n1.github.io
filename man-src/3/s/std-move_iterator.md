---
title: "std::move_iterator(3)"
name: "std-move_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-move_iterator/"
description: "std::move_iterator< _Iterator >"
---

<p>std::move_iterator&lt; _Iterator &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_iterator.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __traits_type::difference_type difference_type
typedef __traits_type::iterator_category iterator_category
using iterator_type
typedef _Iterator pointer
typedef conditional&lt; is_reference&lt; __base_ref &gt;::value, typenameremove_reference&lt; __base_ref &gt;::type &amp;&amp;, __base_ref &gt;::type reference
typedef __traits_type::value_type value_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Iter&gt; constexpr move_iterator (const move_iterator&lt; _Iter &gt; &amp;__i) constexpr move_iterator (iterator_type __i) constexpr iterator_type base () const constexpr reference operator* () const constexpr move_iterator operator+ (difference_type __n) const constexpr move_iterator &amp; operator++ () constexpr move_iterator operator++ (int) constexpr move_iterator &amp; operator+= (difference_type __n) constexpr move_iterator operator- (difference_type __n) const constexpr move_iterator &amp; operator-- () constexpr move_iterator operator-- (int) constexpr move_iterator &amp; operator-= (difference_type __n) constexpr pointer operator-&gt; () const template&lt;typename _Iter&gt; constexpr move_iterator &amp; operator= (const move_iterator&lt; _Iter &gt; &amp;__i) constexpr reference operator[] (difference_type __n) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Iterator&gt;</h3>
<p>class std::move_iterator&lt; _Iterator &gt;&quot;Class template move_iterator is an iterator adapter with the same behavior as the underlying iterator except that its dereference operator implicitly converts the value returned by the underlying iterator's dereference operator to an rvalue reference. Some generic algorithms can be called with move iterators to replace copying with moving.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
