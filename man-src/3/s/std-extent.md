---
title: "std::extent(3)"
name: "std-extent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-extent/"
description: "std::extent< typename, _Uint > – extent"
---

<p>std::extent&lt; typename, _Uint &gt; – extent</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; std::size_t, 0 &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; std::size_t, __v &gt; type
typedef std::size_t value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr std::size_t value</p><h2>Detailed Description</h2> <h3>template&lt;typename, unsigned _Uint&gt;</h3>
<p>struct std::extent&lt; typename, _Uint &gt;&quot;extent</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
