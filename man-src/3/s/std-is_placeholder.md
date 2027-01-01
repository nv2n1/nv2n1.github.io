---
title: "std::is_placeholder(3)"
name: "std-is_placeholder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_placeholder/"
description: "std::is_placeholder< _Tp > – Determines if the given type _Tp is a placeholder in a bind() expression and, if so, which placeholder it is."
---

<p>std::is_placeholder&lt; _Tp &gt; – Determines if the given type _Tp is a placeholder in a bind() expression and, if so, which placeholder it is.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><p>Inherits std::integral_constant&lt; int, 0 &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; int, __v &gt; type
typedef int value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr int value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::is_placeholder&lt; _Tp &gt;&quot;Determines if the given type _Tp is a placeholder in a bind() expression and, if so, which placeholder it is.</p>
<p>C++11 [func.bind.isplace].</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
