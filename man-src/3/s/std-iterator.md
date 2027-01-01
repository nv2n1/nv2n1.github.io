---
title: "std::iterator(3)"
name: "std-iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-iterator/"
description: "std::iterator< _Category, _Tp, _Distance, _Pointer, _Reference > – Common iterator class."
---

<p>std::iterator&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt; – Common iterator class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_iterator_base_types.h&gt;</code></pre><p>Inherited by std::reverse_iterator&lt; iterator &gt;, and std::reverse_iterator&lt; const_iterator &gt;.</p><h3>Public Types</h3><pre><code>typedef _Distance difference_type
Distance between iterators is represented as this type. typedef _Category iterator_category
One of the tag types. typedef _Pointer pointer
This type represents a pointer-to-value_type. typedef _Reference reference
This type represents a reference-to-value_type. typedef _Tp value_type
The type pointedto"bytheiterator.</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt;</h3>
<p>struct std::iterator&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;&quot;Common iterator class.</p>
<p>This class does nothing but define nested typedefs. Iterator classes can inherit from this class to save some work. The typedefs are then used in specializations and overloading.</p>

<p>In particular, there are no default implementations of requirements such as operator++ and the like. (How could there be?)</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt; typedef _Distance <b>std::iterator</b>&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;::difference_type</h3>
<p>Distance between iterators is represented as this type.</p> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt; typedef _Category <b>std::iterator</b>&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;::iterator_category</h3>
<p>One of the <b>tag types</b>.</p> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt; typedef _Pointer <b>std::iterator</b>&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;::pointer</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt; typedef _Reference <b>std::iterator</b>&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;::reference</h3>
<p>This type represents a reference-to-value_type.</p> <h3>template&lt;typename _Category, typename _Tp, typename _Distance = ptrdiff_t, typename _Pointer = _Tp*, typename _Reference = _Tp&amp;&gt; typedef _Tp <b>std::iterator</b>&lt; _Category, _Tp, _Distance, _Pointer, _Reference &gt;::value_type</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
