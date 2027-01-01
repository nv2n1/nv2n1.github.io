---
title: "std::reverse_iterator(3)"
name: "std-reverse_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-reverse_iterator/"
description: "std::reverse_iterator< _Iterator >"
---

<p>std::reverse_iterator&lt; _Iterator &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; iterator_traits&lt; _Iterator &gt;::iterator_category, iterator_traits&lt; _Iterator &gt;::value_type, iterator_traits&lt; _Iterator &gt;::difference_type, iterator_traits&lt; _Iterator &gt;::pointer, iterator_traits&lt; _Iterator &gt;::reference &gt;.</p><h3>Public Types</h3><pre><code>typedef __traits_type::difference_type difference_type
typedef iterator_traits&lt; _Iterator &gt;::iterator_category iterator_category
One of the tag types. typedef _Iterator iterator_type
typedef __traits_type::pointer pointer
typedef __traits_type::reference reference
typedef iterator_traits&lt; _Iterator &gt;::value_type value_type
The type pointedto"bytheiterator.</code></pre><h3>Public Member Functions</h3><p>constexpr reverse_iterator () constexpr reverse_iterator (const reverse_iterator &amp;__x) template&lt;typename _Iter&gt; constexpr reverse_iterator (const reverse_iterator&lt; _Iter &gt; &amp;__x) constexpr reverse_iterator (iterator_type __x) constexpr iterator_type base () const constexpr reference operator* () const constexpr reverse_iterator operator+ (difference_type __n) const constexpr reverse_iterator &amp; operator++ () constexpr reverse_iterator operator++ (int) constexpr reverse_iterator &amp; operator+= (difference_type __n) constexpr reverse_iterator operator- (difference_type __n) const constexpr reverse_iterator &amp; operator-- () constexpr reverse_iterator operator-- (int) constexpr reverse_iterator &amp; operator-= (difference_type __n) constexpr pointer operator-&gt; () const reverse_iterator &amp; operator= (const reverse_iterator &amp;)=default template&lt;typename _Iter&gt; constexpr reverse_iterator &amp; operator= (const reverse_iterator&lt; _Iter &gt; &amp;__x) constexpr reference operator[] (difference_type __n) const</p><h3>Protected Types</h3><pre><code>typedef iterator_traits&lt; _Iterator &gt; __traits_type</code></pre><h3>Protected Attributes</h3><p>_Iterator current</p><h2>Detailed Description</h2> <h3>template&lt;typename _Iterator&gt;</h3>
<p>class std::reverse_iterator&lt; _Iterator &gt;&quot;Bidirectional and random access iterators have corresponding reverse iterator adaptors that iterate through the data structure in the opposite direction. They have the same signatures as the corresponding iterators. The fundamental relation between a reverse iterator and its corresponding iterator i is established by the identity:</p>

<pre>&amp;*(reverse_iterator(i)) == &amp;*(i - 1)
</pre>
<p><i>This mapping is dictated by the fact that while there is always a pointer past the end of an array, there might not be a valid pointer before the beginning of an array.</i> [24.4.1]/1,2</p>

<p>Reverse iterators can be tricky and surprising at first. Their semantics make sense, however, and the trickiness is a side effect of the requirement that the iterators must be safe.</p> <h2>Member Typedef Documentation</h2> <h3>typedef <b>iterator_traits</b>&lt; _Iterator &gt;::iterator_category <b>std::iterator</b>&lt; <b>iterator_traits</b>&lt; _Iterator &gt;::iterator_category, <b>iterator_traits</b>&lt; _Iterator &gt;<b>::value_type</b>, <b>iterator_traits</b>&lt; _Iterator &gt;::difference_type, <b>iterator_traits</b>&lt; _Iterator &gt;::pointer, <b>iterator_traits</b>&lt; _Iterator &gt;::reference &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>typedef <b>iterator_traits</b>&lt; _Iterator &gt;::value_type <b>std::iterator</b>&lt; <b>iterator_traits</b>&lt; _Iterator &gt;<b>::iterator_category</b>, <b>iterator_traits</b>&lt; _Iterator &gt;::value_type, <b>iterator_traits</b>&lt; _Iterator &gt;::difference_type, <b>iterator_traits</b>&lt; _Iterator &gt;::pointer, <b>iterator_traits</b>&lt; _Iterator &gt;::reference &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Iterator&gt; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::reverse_iterator () [inline], [constexpr]</h3>
<p>The default constructor value-initializes member current. If it is a pointer, that means it is zero-initialized.</p>
<p>Referenced by <b>std::reverse_iterator&lt; iterator &gt;::operator+()</b>, and <b>std::reverse_iterator&lt; iterator &gt;::operator-()</b>.</p> <h3>template&lt;typename _Iterator&gt; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::reverse_iterator (iterator_type __x) [inline], [explicit], [constexpr]</h3>
<p>This iterator will move in the opposite direction that x does.</p> <h3>template&lt;typename _Iterator&gt; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::reverse_iterator (const reverse_iterator&lt; _Iterator &gt; &amp; __x) [inline], [constexpr]</h3>
<p>The copy constructor is normal.</p> <h3>template&lt;typename _Iterator&gt; template&lt;typename _Iter&gt; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::reverse_iterator (const reverse_iterator&lt; _Iter &gt; &amp; __x) [inline], [constexpr]</h3>
<p>A reverse_iterator across other types can be copied if the underlying iterator can be converted to the type of current.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Iterator&gt; iterator_type <b>std::reverse_iterator</b>&lt; _Iterator &gt;::base () const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>current, the iterator used for underlying work.</p>
<p>Referenced by <b>std::operator==()</b>.</p> <h3>template&lt;typename _Iterator&gt; reference <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator* () const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>A reference to the value at --current</p>
<p>This requires that --current is dereferenceable.</p>

<p><b>Warning</b></p>
<p>This implementation requires that for an iterator of the underlying iterator type, x, a reference obtained by *x remains valid after x has been modified or destroyed. This is a bug: http://gcc.gnu.org/PR51823</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator+ (difference_type __n) const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>A reverse_iterator that refers to current - <i>__n</i></p>
<p>The underlying iterator must be a Random Access Iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator &amp; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator++ () [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>*this</p>
<p>Decrements the underlying iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator++ (int ) [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>The original value of *this</p>
<p>Decrements the underlying iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator &amp; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator+= (difference_type __n) [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>*this</p>
<p>Moves the underlying iterator backwards <i>__n</i> steps. The underlying iterator must be a Random Access Iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator- (difference_type __n) const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>A reverse_iterator that refers to current - <i>__n</i></p>
<p>The underlying iterator must be a Random Access Iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator &amp; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator-- () [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>*this</p>
<p>Increments the underlying iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator-- (int ) [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>A reverse_iterator with the previous value of *this</p>
<p>Increments the underlying iterator.</p> <h3>template&lt;typename _Iterator&gt; reverse_iterator &amp; <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator-= (difference_type __n) [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>*this</p>
<p>Moves the underlying iterator forwards <i>__n</i> steps. The underlying iterator must be a Random Access Iterator.</p> <h3>template&lt;typename _Iterator&gt; pointer <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator-&gt; () const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>A pointer to the value at --current</p>
<p>This requires that --current is dereferenceable.</p> <h3>template&lt;typename _Iterator&gt; reference <b>std::reverse_iterator</b>&lt; _Iterator &gt;::operator[] (difference_type __n) const [inline], [constexpr]</h3>
<p><b>Returns</b></p>
<p>The value at current - <i>__n</i> - 1</p>
<p>The underlying iterator must be a Random Access Iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
