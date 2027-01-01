---
title: "std::ratio_greater_equal(3)"
name: "std-ratio_greater_equal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-ratio_greater_equal/"
description: "std::ratio_greater_equal< _R1, _R2 > – ratio_greater_equal"
---

<p>std::ratio_greater_equal&lt; _R1, _R2 &gt; – ratio_greater_equal</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ratio&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, !ratio_less&lt; _R1, _R2 &gt;::value &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _R1, typename _R2&gt;</h3>
<p>struct std::ratio_greater_equal&lt; _R1, _R2 &gt;&quot;ratio_greater_equal</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
