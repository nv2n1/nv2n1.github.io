---
title: "std::insert_iterator(3)"
name: "std-insert_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-insert_iterator/"
description: "std::insert_iterator< _Container > – Turns assignment into insertion."
---

<p>std::insert_iterator&lt; _Container &gt; – Turns assignment into insertion.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; output_iterator_tag, void, void, void, void &gt;.</p><h3>Public Types</h3><pre><code>typedef _Container container_type
A nested typedef for the type of whatever container you used. typedef void difference_type
Distance between iterators is represented as this type. typedef output_iterator_tag iterator_category
One of the tag types. typedef void pointer
This type represents a pointer-to-value_type. typedef void reference
This type represents a reference-to-value_type. typedef void value_type
The type pointedto"bytheiterator.</code></pre><h3>Public Member Functions</h3><pre><code>constexpr insert_iterator (_Container &amp;__x, _Iter __i)
constexpr insert_iterator &amp; operator* ()
Simply returns *this. constexpr insert_iterator &amp; operator++ ()
Simply returns *this. (This iterator does not move.). constexpr insert_iterator &amp; operator++ (int)
Simply returns *this. (This iterator does not move.). constexpr insert_iterator &amp; operator= (const typename _Container::value_type &amp;__value)
constexpr insert_iterator &amp; operator= (typename _Container::value_type &amp;&amp;__value)</code></pre><h3>Protected Attributes</h3><p>_Container * container _Iter iter</p><h2>Detailed Description</h2> <h3>template&lt;typename _Container&gt;</h3>
<p>class std::insert_iterator&lt; _Container &gt;&quot;Turns assignment into insertion.</p>
<p>These are output iterators, constructed from a container-of-T. Assigning a T to the iterator inserts it in the container at the iterator's position, rather than overwriting the value at that position.</p>

<p>(Sequences will actually insert a <i>copy</i> of the value before the iterator's position.)</p>

<p>Tip: Using the inserter function to create these iterators can save typing.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Container&gt; typedef _Container <b>std::insert_iterator</b>&lt; _Container &gt;::container_type</h3>
<p>A nested typedef for the type of whatever container you used.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>typedef <b>output_iterator_tag</b> <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Container&gt; <b>std::insert_iterator</b>&lt; _Container &gt;::insert_iterator (_Container &amp; __x, _Iter __i) [inline], [constexpr]</h3>
<p>The only way to create this iterator is with a container and an initial position (a normal iterator into the container).</p>
<p>References <b>std::__addressof()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Container&gt; <b>insert_iterator</b> &amp; <b>std::insert_iterator</b>&lt; _Container &gt;::operator* () [inline], [constexpr]</h3>
<p>Simply returns *this.</p> <h3>template&lt;typename _Container&gt; <b>insert_iterator</b> &amp; <b>std::insert_iterator</b>&lt; _Container &gt;::operator++ () [inline], [constexpr]</h3>
<p>Simply returns *this. (This iterator does not <i>move</i>.).</p> <h3>template&lt;typename _Container&gt; <b>insert_iterator</b> &amp; <b>std::insert_iterator</b>&lt; _Container &gt;::operator++ (int ) [inline], [constexpr]</h3>
<p>Simply returns *this. (This iterator does not <i>move</i>.).</p> <h3>template&lt;typename _Container&gt; <b>insert_iterator</b> &amp; <b>std::insert_iterator</b>&lt; _Container &gt;::operator= (const typename _Container::value_type &amp; __value) [inline], [constexpr]</h3>
<p><b>Parameters</b></p>
<p><i>__value</i> An instance of whatever type container_type::const_reference is; presumably a reference-to-const T for container&lt;T&gt;.</p>
<p><b>Returns</b></p>
<p>This iterator, for chained operations.</p>
<p>This kind of iterator maintains its own position in the container. Assigning a value to the iterator will insert the value into the container at the place before the iterator.</p>

<p>The position is maintained such that subsequent assignments will insert values immediately after one another. For example,</p>

<pre>// vector v contains A and Z
insert_iterator i (v, ++v.begin());
i = 1;
i = 2;
i = 3;
// vector v contains A, 1, 2, 3, and Z
</pre>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
