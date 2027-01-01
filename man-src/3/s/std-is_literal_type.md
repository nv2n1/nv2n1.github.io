---
title: "std::is_literal_type(3)"
name: "std-is_literal_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_literal_type/"
description: "std::is_literal_type< _Tp >"
---

<p>std::is_literal_type&lt; _Tp &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, __is_literal_type(_Tp)&gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::is_literal_type&lt; _Tp &gt;&quot;is_literal_type</p>
<p><b>Deprecated</b></p>
<p>Deprecated in C++20. The idea of a literal type isn't useful.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
