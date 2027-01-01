---
title: "std::alignment_of(3)"
name: "std-alignment_of"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-alignment_of/"
description: "std::alignment_of< _Tp > – alignment_of"
---

<p>std::alignment_of&lt; _Tp &gt; – alignment_of</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; std::size_t, alignof(_Tp)&gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; std::size_t, __v &gt; type
typedef std::size_t value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr std::size_t value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::alignment_of&lt; _Tp &gt;&quot;alignment_of</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
