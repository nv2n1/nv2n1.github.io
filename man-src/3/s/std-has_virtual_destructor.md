---
title: "std::has_virtual_destructor(3)"
name: "std-has_virtual_destructor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-has_virtual_destructor/"
description: "std::has_virtual_destructor< _Tp > – has_virtual_destructor"
---

<p>std::has_virtual_destructor&lt; _Tp &gt; – has_virtual_destructor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, __has_virtual_destructor(_Tp)&gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::has_virtual_destructor&lt; _Tp &gt;&quot;has_virtual_destructor</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
