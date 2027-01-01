---
title: "std::istreambuf_iterator(3)"
name: "std-istreambuf_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-istreambuf_iterator/"
description: "std::istreambuf_iterator< _CharT, _Traits > – Provides input iterator semantics for streambufs."
---

<p>std::istreambuf_iterator&lt; _CharT, _Traits &gt; – Provides input iterator semantics for streambufs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;streambuf_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; input_iterator_tag, _CharT, _Traits::off_type, _CharT *, _CharT &gt;.</p><h3>Public Types</h3><pre><code>typedef _Traits::off_type difference_type
Distance between iterators is represented as this type. typedef input_iterator_tag iterator_category
One of the tag types. typedef _CharT * pointer
This type represents a pointer-to-value_type. typedef _CharT reference
This type represents a reference-to-value_type. typedef _CharT value_type
The type pointedto"bytheiterator.
typedef _CharT char_type
Public typedefs. typedef _Traits traits_type
Public typedefs. typedef _Traits::int_type int_type
Public typedefs. typedef basic_streambuf&lt; _CharT, _Traits &gt; streambuf_type
Public typedefs. typedef basic_istream&lt; _CharT, _Traits &gt; istream_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>constexpr istreambuf_iterator () noexcept Construct end of input stream iterator. istreambuf_iterator (const istreambuf_iterator &amp;) noexcept=default istreambuf_iterator (istream_type &amp;__s) noexcept Construct start of input stream iterator. istreambuf_iterator (streambuf_type *__s) noexcept Construct start of streambuf iterator. bool equal (const istreambuf_iterator &amp;__b) const Return true both iterators are end or both are not end. char_type operator* () const Return the current character pointed to by iterator. This returns streambuf.sgetc(). It cannot be assigned. NB: The result of operator*() on an end of stream is undefined. istreambuf_iterator &amp; operator++ () Advance the iterator. Calls streambuf.sbumpc(). istreambuf_iterator operator++ (int) Advance the iterator. Calls streambuf.sbumpc(). istreambuf_iterator &amp; operator= (const istreambuf_iterator &amp;) noexcept=default</p><h3>Friends</h3><pre><code>template&lt;bool _IsMove, typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, _CharT2 * &gt;::__type __copy_move_a2 (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, _CharT2 *)
template&lt;typename _CharT2, typename _Size&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, _CharT2 * &gt;::__type __copy_n_a (istreambuf_iterator&lt; _CharT2 &gt;, _Size, _CharT2 *, bool)
template&lt;typename _CharT2, typename _Distance&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, void &gt;::__type advance (istreambuf_iterator&lt; _CharT2 &gt; &amp;, _Distance)
template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, ostreambuf_iterator&lt; _CharT2 &gt; &gt;::__type copy (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, ostreambuf_iterator&lt; _CharT2 &gt;)
template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, istreambuf_iterator&lt; _CharT2 &gt; &gt;::__type find (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, const _CharT2 &amp;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::istreambuf_iterator&lt; _CharT, _Traits &gt;&quot;Provides input iterator semantics for streambufs.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _CharT <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>typedef _Traits::off_type <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _CharT, _Traits::off_type, _CharT *, _CharT &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _Traits::int_type <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::int_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef <b>basic_istream</b>&lt;_CharT, _Traits&gt; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::istream_type</h3>
<p>Public typedefs.</p> <h3>typedef <b>input_iterator_tag</b> <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _CharT, _Traits::off_type, _CharT *, _CharT &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>typedef _CharT * <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _CharT, _Traits::off_type, _CharT *, _CharT &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef _CharT <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _CharT, _Traits::off_type, _CharT *, _CharT &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef <b>basic_streambuf</b>&lt;_CharT, _Traits&gt; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::streambuf_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _Traits <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::traits_type</h3>
<p>Public typedefs.</p> <h3>typedef _CharT <b>std::iterator</b>&lt; <b>input_iterator_tag</b>, _CharT, _Traits::off_type, _CharT *, _CharT &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::istreambuf_iterator () [inline], [constexpr], [noexcept]</h3>
<p>Construct end of input stream iterator.</p>
<p>Referenced by <b>equal()</b>, and <b>operator++()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::istreambuf_iterator (<b>istream_type</b> &amp; __s) [inline], [noexcept]</h3>
<p>Construct start of input stream iterator.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::istreambuf_iterator (<b>streambuf_type</b> * __s) [inline], [noexcept]</h3>
<p>Construct start of streambuf iterator.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::equal (const <b>istreambuf_iterator</b>&lt; _CharT, _Traits &gt; &amp; __b) const [inline]</h3>
<p>Return true both iterators are end or both are not end.</p>
<p>References <b>istreambuf_iterator()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>char_type</b> <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator* () const [inline]</h3>
<p>Return the current character pointed to by iterator. This returns streambuf.sgetc(). It cannot be assigned. NB: The result of operator*() on an end of stream is undefined.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>istreambuf_iterator</b> &amp; <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator++ () [inline]</h3>
<p>Advance the iterator. Calls streambuf.sbumpc().</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>istreambuf_iterator</b> <b>std::istreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator++ (int ) [inline]</h3>
<p>Advance the iterator. Calls streambuf.sbumpc().</p>
<p>References <b>istreambuf_iterator()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
