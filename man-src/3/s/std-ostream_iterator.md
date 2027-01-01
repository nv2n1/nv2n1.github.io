---
title: "std::ostream_iterator(3)"
name: "std-ostream_iterator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ostream_iterator/"
description: "std::ostream_iterator< _Tp, _CharT, _Traits > – Provides output iterator semantics for streams."
---

<p>std::ostream_iterator&lt; _Tp, _CharT, _Traits &gt; – Provides output iterator semantics for streams.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stream_iterator.h&gt;</code></pre><p>Inherits std::iterator&lt; output_iterator_tag, void, void, void, void &gt;.</p><h3>Public Types</h3><pre><code>typedef void difference_type
Distance between iterators is represented as this type. typedef output_iterator_tag iterator_category
One of the tag types. typedef void pointer
This type represents a pointer-to-value_type. typedef void reference
This type represents a reference-to-value_type. typedef void value_type
The type pointedto"bytheiterator.
typedef _CharT char_type
Public typedef. typedef _Traits traits_type
Public typedef. typedef basic_ostream&lt; _CharT, _Traits &gt; ostream_type
Public typedef.</code></pre><h3>Public Member Functions</h3><p>ostream_iterator (const ostream_iterator &amp;__obj) Copy constructor. ostream_iterator (ostream_type &amp;__s) Construct from an ostream. ostream_iterator (ostream_type &amp;__s, const _CharT *__c) ostream_iterator &amp; operator* () ostream_iterator &amp; operator++ () ostream_iterator &amp; operator++ (int) ostream_iterator &amp; operator= (const _Tp &amp;__value) Writes value to underlying ostream using operator&lt;&lt;. If constructed with delimiter string, writes delimiter to ostream. ostream_iterator &amp; operator= (const ostream_iterator &amp;)=default</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt;</h3>
<p>class std::ostream_iterator&lt; _Tp, _CharT, _Traits &gt;&quot;Provides output iterator semantics for streams.</p>
<p>This class provides an iterator to write to an ostream. The type Tp is the only type written by this iterator and there must be an operator&lt;&lt;(Tp) defined.</p>

<p><b>Template Parameters</b></p>
<p><i>_Tp</i> The type to write to the ostream.
<br/>
<i>_CharT</i> The ostream char_type.
<br/>
<i>_Traits</i> The ostream char_traits.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; typedef _CharT <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::char_type</h3>
<p>Public typedef.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::difference_type [inherited]</h3>
<p>Distance between iterators is represented as this type.</p> <h3>typedef <b>output_iterator_tag</b> <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::iterator_category [inherited]</h3>
<p>One of the <b>tag types</b>.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; typedef <b>basic_ostream</b>&lt;_CharT, _Traits&gt; <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::ostream_type</h3>
<p>Public typedef.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::pointer [inherited]</h3>
<p>This type represents a pointer-to-value_type.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::reference [inherited]</h3>
<p>This type represents a reference-to-value_type.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; typedef _Traits <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::traits_type</h3>
<p>Public typedef.</p> <h3>typedef void <b>std::iterator</b>&lt; <b>output_iterator_tag</b>, void, void, void, void &gt;::value_type [inherited]</h3>
<p>The type &quot;pointed to&quot; by the iterator.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::ostream_iterator (<b>ostream_type</b> &amp; __s) [inline]</h3>
<p>Construct from an ostream.</p>
<p>References <b>std::__addressof()</b>.</p>
<p>Referenced by <b>ostream_iterator()</b>.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::ostream_iterator (<b>ostream_type</b> &amp; __s, const _CharT * __c) [inline]</h3>
<p>Construct from an ostream.</p>

<p>The delimiter string <i>c</i> is written to the stream after every Tp written to the stream. The delimiter is not copied, and thus must not be destroyed while this iterator is in use.</p>

<p><b>Parameters</b></p>
<p><i>__s</i> Underlying ostream to write to.
<br/>
<i>__c</i> CharT delimiter string to insert.</p>
<p>References <b>std::__addressof()</b>.</p> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::ostream_iterator (const ostream_iterator&lt; _Tp, _CharT, _Traits &gt; &amp; __obj) [inline]</h3>
<p>Copy constructor.</p>
<p>References <b>ostream_iterator()</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Tp, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt; <b>ostream_iterator</b> &amp; <b>std::ostream_iterator</b>&lt; _Tp, _CharT, _Traits &gt;::operator= (const _Tp &amp; __value) [inline]</h3>
<p>Writes <i>value</i> to underlying ostream using operator&lt;&lt;. If constructed with delimiter string, writes delimiter to ostream.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
