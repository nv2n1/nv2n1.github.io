---
title: "std::istream_iterator(3)"
name: "std-istream_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-istream_iterator/"
description: "std::istream_iterator< _Tp, _CharT, _Traits, _Dist > – Provides input iterator semantics for streams."
---

<p>std::istream_iterator&lt; _Tp, _CharT, _Traits, _Dist &gt; – Provides input iterator semantics for streams.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stream_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; input_iterator_tag, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;.</p><h3>Public Types</h3><pre><code>typedef _CharT char_type
typedef ptrdiff_t difference_type
Distance between iterators is represented as this type. typedef basic_istream&lt; _CharT, _Traits &gt; istream_type
typedef input_iterator_tag iterator_category
One of the tag types. typedef const _Tp * pointer
This type represents a pointer-to-value_type. typedef const _Tp &amp; reference
This type represents a reference-to-value_type. typedef _Traits traits_type
typedef _Tp value_type
The type pointedto"bytheiterator.</code></pre><h3>Public Member Functions</h3><p>constexpr istream_iterator () Construct end of input stream iterator. istream_iterator (const istream_iterator &amp;__obj) istream_iterator (istream_type &amp;__s) Construct start of input stream iterator. const _Tp &amp; operator* () const istream_iterator &amp; operator++ () istream_iterator operator++ (int) const _Tp * operator-&gt; () const istream_iterator &amp; operator= (const istream_iterator &amp;)=default</p><h3>Friends</h3><p>bool operator!= (const istream_iterator &amp;__x, const istream_iterator &amp;__y) Return true if the iterators refer to different streams, or if one is at end-of-stream and the other is not. bool operator== (const istream_iterator &amp;__x, const istream_iterator &amp;__y) Return true if the iterators refer to the same stream, or are both at end-of-stream.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;, typename _Dist = ptrdiff_t&gt;</h3>
<p>class std::istream_iterator&lt; _Tp, _CharT, _Traits, _Dist &gt;&quot;Provides input iterator semantics for streams.</p> <h2>Member Typedef Documentation</h2> <h3>typedef ptrdiff_t <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>typedef <b>input_iterator_tag</b> <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>typedef const _Tp * <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef const _Tp &amp; <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>typedef _Tp <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _Tp, ptrdiff_t, const _Tp *, const _Tp &amp; &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;, typename _Dist = ptrdiff_t&gt; <b>std::istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt;::istream_iterator () [inline], [constexpr]</h3>
<p>Construct end of input stream iterator.</p>
<p>Referenced by <b>operator!=</b>, and <b>operator==</b>.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;, typename _Dist = ptrdiff_t&gt; <b>std::istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt;::istream_iterator (istream_type &amp; __s) [inline]</h3>
<p>Construct start of input stream iterator.</p>
<p>References <b>std::__addressof()</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;, typename _Dist = ptrdiff_t&gt; bool operator!= (const <b>istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt; &amp; __x, const <b>istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt; &amp; __y) [friend]</h3>
<p>Return true if the iterators refer to different streams, or if one is at end-of-stream and the other is not.</p>
<p>References <b>istream_iterator()</b>.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;, typename _Dist = ptrdiff_t&gt; bool operator== (const <b>istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt; &amp; __x, const <b>istream_iterator</b>&lt; _Tp, _CharT, _Traits, _Dist &gt; &amp; __y) [friend]</h3>
<p>Return true if the iterators refer to the same stream, or are both at end-of-stream.</p>
<p>References <b>istream_iterator()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
