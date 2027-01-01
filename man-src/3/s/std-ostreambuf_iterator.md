---
title: "std::ostreambuf_iterator(3)"
name: "std-ostreambuf_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ostreambuf_iterator/"
description: "std::ostreambuf_iterator< _CharT, _Traits > – Provides output iterator semantics for streambufs."
---

<p>std::ostreambuf_iterator&lt; _CharT, _Traits &gt; – Provides output iterator semantics for streambufs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;streambuf_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; output_iterator_tag, void, void, void, void &gt;.</p><h3>Public Types</h3><pre><code>typedef void difference_type
Distance between iterators is represented as this type. typedef output_iterator_tag iterator_category
One of the tag types. typedef void pointer
This type represents a pointer-to-value_type. typedef void reference
This type represents a reference-to-value_type. typedef void value_type
The type pointedto"bytheiterator.
typedef _CharT char_type
Public typedefs. typedef _Traits traits_type
Public typedefs. typedef basic_streambuf&lt; _CharT, _Traits &gt; streambuf_type
Public typedefs. typedef basic_ostream&lt; _CharT, _Traits &gt; ostream_type
Public typedefs.</code></pre><h3>Public Member Functions</h3><p>ostreambuf_iterator (ostream_type &amp;__s) noexcept Construct output iterator from ostream. ostreambuf_iterator (streambuf_type *__s) noexcept Construct output iterator from streambuf. ostreambuf_iterator &amp; _M_put (const _CharT *__ws, streamsize __len) bool failed () const noexcept Return true if previous operator=() failed. ostreambuf_iterator &amp; operator* () Return *this. ostreambuf_iterator &amp; operator++ () Return *this. ostreambuf_iterator &amp; operator++ (int) Return *this. ostreambuf_iterator &amp; operator= (_CharT __c) Write character to streambuf. Calls streambuf.sputc().</p><h3>Friends</h3><pre><code>template&lt;typename _CharT2&gt; __gnu_cxx::__enable_if&lt; __is_char&lt; _CharT2 &gt;::__value, ostreambuf_iterator&lt; _CharT2 &gt; &gt;::__type copy (istreambuf_iterator&lt; _CharT2 &gt;, istreambuf_iterator&lt; _CharT2 &gt;, ostreambuf_iterator&lt; _CharT2 &gt;)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::ostreambuf_iterator&lt; _CharT, _Traits &gt;&quot;Provides output iterator semantics for streambufs.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _CharT <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::char_type</h3>
<p>Public typedefs.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>typedef <b>output_iterator_tag</b> <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef <b>basic_ostream</b>&lt;_CharT, _Traits&gt; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::ostream_type</h3>
<p>Public typedefs.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef <b>basic_streambuf</b>&lt;_CharT, _Traits&gt; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::streambuf_type</h3>
<p>Public typedefs.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _Traits <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::traits_type</h3>
<p>Public typedefs.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::ostreambuf_iterator (<b>ostream_type</b> &amp; __s) [inline], [noexcept]</h3>
<p>Construct output iterator from ostream.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::ostreambuf_iterator (<b>streambuf_type</b> * __s) [inline], [noexcept]</h3>
<p>Construct output iterator from streambuf.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; bool <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::failed () const [inline], [noexcept]</h3>
<p>Return true if previous operator=() failed.</p>
<p>Referenced by <b>std::basic_ostream&lt; _CharT, _Traits &gt;::operator&lt;&lt;()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>ostreambuf_iterator</b> &amp; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator* () [inline]</h3>
<p>Return *this.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>ostreambuf_iterator</b> &amp; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator++ () [inline]</h3>
<p>Return *this.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>ostreambuf_iterator</b> &amp; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator++ (int ) [inline]</h3>
<p>Return *this.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>ostreambuf_iterator</b> &amp; <b>std::ostreambuf_iterator</b>&lt; _CharT, _Traits &gt;::operator= (_CharT __c) [inline]</h3>
<p>Write character to streambuf. Calls streambuf.sputc().</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
