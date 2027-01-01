---
title: "std::is_bind_expression(3)"
name: "std-is_bind_expression"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_bind_expression/"
description: "std::is_bind_expression< _Tp > – Determines if the given type _Tp is a function object that should be treated as a subexpression when evaluating calls to function objects returned by bind()."
---

<p>std::is_bind_expression&lt; _Tp &gt; – Determines if the given type _Tp is a function object that should be treated as a subexpression when evaluating calls to function objects returned by bind().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, false &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::is_bind_expression&lt; _Tp &gt;&quot;Determines if the given type _Tp is a function object that should be treated as a subexpression when evaluating calls to function objects returned by bind().</p>
<p>C++11 [func.bind.isbind].</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
