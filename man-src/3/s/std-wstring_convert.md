---
title: "std::wstring_convert(3)"
name: "std-wstring_convert"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-wstring_convert/"
description: "std::wstring_convert< _Codecvt, _Elem, _Wide_alloc, _Byte_alloc > – String conversions."
---

<p>std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt; – String conversions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale_conv.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef basic_string&lt; char, char_traits&lt; char &gt;, _Byte_alloc &gt; byte_string
typedef wide_string::traits_type::int_type int_type
typedef _Codecvt::state_type state_type
typedef basic_string&lt; _Elem, char_traits&lt; _Elem &gt;, _Wide_alloc &gt; wide_string</code></pre><h3>Public Member Functions</h3><p>wstring_convert () Default constructor. wstring_convert (_Codecvt *__pcvt) wstring_convert (_Codecvt *__pcvt, state_type __state) wstring_convert (const byte_string &amp;__byte_err, const wide_string &amp;__wide_err=wide_string()) wstring_convert (const wstring_convert &amp;)=delete size_t converted () const noexcept The number of elements successfully converted in the last conversion. wstring_convert &amp; operator= (const wstring_convert &amp;)=delete state_type state () const The final conversion state of the last conversion.</p><p>wide_string from_bytes (char __byte) Convert from bytes. wide_string from_bytes (const char *__ptr) Convert from bytes. wide_string from_bytes (const byte_string &amp;__str) Convert from bytes. wide_string from_bytes (const char *__first, const char *__last) Convert from bytes.</p><p>byte_string to_bytes (_Elem __wchar) Convert to bytes. byte_string to_bytes (const _Elem *__ptr) Convert to bytes. byte_string to_bytes (const wide_string &amp;__wstr) Convert to bytes. byte_string to_bytes (const _Elem *__first, const _Elem *__last) Convert to bytes.</p><h2>Detailed Description</h2> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt;</h3>
<p>class std::wstring_convert&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;&quot;String conversions.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::wstring_convert () [inline]</h3>
<p>Default constructor.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::wstring_convert (_Codecvt * __pcvt) [inline], [explicit]</h3>
<p>Constructor.</p>

<p><b>Parameters</b></p>
<p><i>__pcvt</i> The facet to use for conversions.</p>
<p>Takes ownership of __pcvt and will delete it in the destructor.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::wstring_convert (_Codecvt * __pcvt, state_type __state) [inline]</h3>
<p>Construct with an initial converstion state.</p>

<p><b>Parameters</b></p>
<p><i>__pcvt</i> The facet to use for conversions.
<br/>
<i>__state</i> Initial conversion state.</p>
<p>Takes ownership of __pcvt and will delete it in the destructor. The object's conversion state will persist between conversions.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::wstring_convert (const byte_string &amp; __byte_err, const wide_string &amp; __wide_err = wide_string()) [inline], [explicit]</h3>
<p>Construct with error strings.</p>

<p><b>Parameters</b></p>
<p><i>__byte_err</i> A string to return on failed conversions.
<br/>
<i>__wide_err</i> A wide string to return on failed conversions.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; size_t <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::converted () const [inline], [noexcept]</h3>
<p>The number of elements successfully converted in the last conversion.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; wide_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes (char __byte) [inline]</h3>
<p>Convert from bytes.</p>
<p>References <b>from_bytes()</b>.</p>
<p>Referenced by <b>from_bytes()</b>, <b>from_bytes()</b>, and <b>from_bytes()</b>.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; wide_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes (const byte_string &amp; __str) [inline]</h3>
<p>Convert from bytes.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::data()</b>, <b>from_bytes()</b>, and <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::size()</b>.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; wide_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes (const char * __first, const char * __last) [inline]</h3>
<p>Convert from bytes.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; wide_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::from_bytes (const char * __ptr) [inline]</h3>
<p>Convert from bytes.</p>
<p>References <b>from_bytes()</b>.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; state_type <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::state () const [inline]</h3>
<p>The final conversion state of the last conversion.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; byte_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes (_Elem __wchar) [inline]</h3>
<p>Convert to bytes.</p>
<p>References <b>to_bytes()</b>.</p>
<p>Referenced by <b>to_bytes()</b>, <b>to_bytes()</b>, and <b>to_bytes()</b>.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; byte_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes (const _Elem * __first, const _Elem * __last) [inline]</h3>
<p>Convert to bytes.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; byte_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes (const _Elem * __ptr) [inline]</h3>
<p>Convert to bytes.</p>
<p>References <b>std::basic_string&lt; _Elem, char_traits&lt; _Elem &gt;, _Wide_alloc &gt;::length()</b>, and <b>to_bytes()</b>.</p> <h3>template&lt;typename _Codecvt, typename _Elem = wchar_t, typename _Wide_alloc = allocator&lt;_Elem&gt;, typename _Byte_alloc = allocator&lt;char&gt;&gt; byte_string <b>std::wstring_convert</b>&lt; _Codecvt, _Elem, _Wide_alloc, _Byte_alloc &gt;::to_bytes (const wide_string &amp; __wstr) [inline]</h3>
<p>Convert to bytes.</p>
<p>References <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::data()</b>, <b>std::basic_string&lt; _CharT, _Traits, _Alloc &gt;::size()</b>, and <b>to_bytes()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
