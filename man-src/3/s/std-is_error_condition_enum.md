---
title: "std::is_error_condition_enum(3)"
name: "std-is_error_condition_enum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-is_error_condition_enum/"
description: "std::is_error_condition_enum< _Tp > – is_error_condition_enum"
---

<p>std::is_error_condition_enum&lt; _Tp &gt; – is_error_condition_enum</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;system_error&gt;</code></pre><p>Inherits std::integral_constant&lt; bool, false &gt;.</p><h3>Public Types</h3><pre><code>typedef integral_constant&lt; bool, __v &gt; type
typedef bool value_type</code></pre><h3>Public Member Functions</h3><p>constexpr operator value_type () const noexcept constexpr value_type operator() () const noexcept</p><h3>Static Public Attributes</h3><p>static constexpr bool value</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::is_error_condition_enum&lt; _Tp &gt;&quot;is_error_condition_enum</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
