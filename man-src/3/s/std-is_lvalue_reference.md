---
title: "std::is_lvalue_reference(3)"
name: "std-is_lvalue_reference"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_lvalue_reference/"
description: "std::is_lvalue_reference< typename > – is_lvalue_reference"
---

<p>std::is_lvalue_reference&lt; typename &gt; – is_lvalue_reference</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;type_traits&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, false &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename&gt;</h3>
<p>struct std::is_lvalue_reference&lt; typename &gt;&quot;is_lvalue_reference</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
