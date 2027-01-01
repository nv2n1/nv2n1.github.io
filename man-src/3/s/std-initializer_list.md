---
title: "std::initializer_list(3)"
name: "std-initializer_list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-initializer_list/"
description: "std::initializer_list< _E > – initializer_list"
---

<p>std::initializer_list&lt; _E &gt; – initializer_list</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;initializer_list&gt;</code></pre><h3>Public Types</h3><pre><code>typedef const _E * const_iterator
typedef const _E &amp; const_reference
typedef const _E * iterator
typedef const _E &amp; reference
typedef size_t size_type
typedef _E value_type</code></pre><h3>Public Member Functions</h3><p>constexpr const_iterator begin () const noexcept constexpr const_iterator end () const noexcept constexpr size_type size () const noexcept</p><h3>Related Symbols</h3><p>(Note that these are not member symbols.) template&lt;class _Tp&gt; constexpr const _Tp * begin (initializer_list&lt; _Tp &gt; __ils) noexcept Return an iterator pointing to the first element of the initializer_list. template&lt;class _Tp&gt; constexpr const _Tp * end (initializer_list&lt; _Tp &gt; __ils) noexcept Return an iterator pointing to one past the last element of the initializer_list.</p><h2>Detailed Description</h2> <h3>template&lt;class _E&gt;</h3>
<p>class std::initializer_list&lt; _E &gt;&quot;initializer_list</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;class _Tp&gt; const _Tp * begin (initializer_list&lt; _Tp &gt; __ils) [related]</h3>
<p>Return an iterator pointing to the first element of the initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__ils</i> Initializer list.</p> <h3>template&lt;class _Tp&gt; const _Tp * end (initializer_list&lt; _Tp &gt; __ils) [related]</h3>
<p>Return an iterator pointing to one past the last element of the initializer_list.</p>
<p><b>Parameters</b></p>
<p><i>__ils</i> Initializer list.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
