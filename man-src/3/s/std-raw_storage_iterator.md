---
title: "std::raw_storage_iterator(3)"
name: "std-raw_storage_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-raw_storage_iterator/"
description: "std::raw_storage_iterator< _OutputIterator, _Tp >"
---

<p>std::raw_storage_iterator&lt; _OutputIterator, _Tp &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_raw_storage_iter.h&gt;</code></pre><p>Inherits std::iterator&lt; output_iterator_tag, void, void, void, void &gt;.</p><h3>Public Types</h3><pre><code>typedef void difference_type
Distance between iterators is represented as this type. typedef output_iterator_tag iterator_category
One of the tag types. typedef void pointer
This type represents a pointer-to-value_type. typedef void reference
This type represents a reference-to-value_type. typedef void value_type
The type pointedto"bytheiterator.</code></pre><h3>Public Member Functions</h3><pre><code>raw_storage_iterator (_OutputIterator __x)
_OutputIterator base () const
raw_storage_iterator &amp; operator* ()
raw_storage_iterator &amp; operator++ ()
raw_storage_iterator operator++ (int)
raw_storage_iterator &amp; operator= (_Tp &amp;&amp;__element)
raw_storage_iterator &amp; operator= (const _Tp &amp;__element)</code></pre><h3>Protected Attributes</h3><p>_OutputIterator _M_iter</p><h2>Detailed Description</h2> <h3>template&lt;class _OutputIterator, class _Tp&gt;</h3>
<p>class std::raw_storage_iterator&lt; _OutputIterator, _Tp &gt;&quot;This iterator class lets algorithms store their results into uninitialized memory.</p> <h2>Member Typedef Documentation</h2> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>typedef <b>output_iterator_tag</b> <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
