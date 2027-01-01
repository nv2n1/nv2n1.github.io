---
title: "std::is_polymorphic(3)"
name: "std-is_polymorphic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_polymorphic/"
description: "std::is_polymorphic< _Tp > – is_polymorphic"
---

<p>std::is_polymorphic&lt; _Tp &gt; – is_polymorphic</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, __is_polymorphic(_Tp)&gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::is_polymorphic&lt; _Tp &gt;&quot;is_polymorphic</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
