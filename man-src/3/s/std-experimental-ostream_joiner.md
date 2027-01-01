---
title: "std::experimental::ostream_joiner(3)"
name: "std-experimental-ostream_joiner"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-experimental-ostream_joiner/"
description: "std::experimental::ostream_joiner< _DelimT, _CharT, _Traits > – Output iterator that inserts a delimiter between elements."
---

<p>std::experimental::ostream_joiner&lt; _DelimT, _CharT, _Traits &gt; – Output iterator that inserts a delimiter between elements.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iterator&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _CharT char_type
typedef void difference_type
typedef output_iterator_tag iterator_category
typedef basic_ostream&lt; _CharT, _Traits &gt; ostream_type
typedef void pointer
typedef void reference
typedef _Traits traits_type
typedef void value_type</code></pre><h3>Public Member Functions</h3><pre><code>ostream_joiner (ostream_type &amp;__os, _DelimT &amp;&amp;__delimiter) noexcept(is_nothrow_move_constructible_v&lt; _DelimT &gt;)
ostream_joiner (ostream_type &amp;__os, const _DelimT &amp;__delimiter) noexcept(is_nothrow_copy_constructible_v&lt; _DelimT &gt;)
ostream_joiner &amp; operator* () noexcept
ostream_joiner &amp; operator++ () noexcept
ostream_joiner &amp; operator++ (int) noexcept
template&lt;typename _Tp&gt; ostream_joiner &amp; operator= (const _Tp &amp;__value)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _DelimT, typename _CharT = char, typename _Traits = char_traits&lt;_CharT&gt;&gt;</h3>
<p>class std::experimental::ostream_joiner&lt; _DelimT, _CharT, _Traits &gt;&quot;Output iterator that inserts a delimiter between elements.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
