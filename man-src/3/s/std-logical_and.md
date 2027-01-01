---
title: "std::logical_and(3)"
name: "std-logical_and"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-logical_and/"
description: "std::logical_and< _Tp > – One of the Boolean operations functors."
---

<p>std::logical_and&lt; _Tp &gt; – One of the <b>Boolean operations functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::binary_function&lt; _Tp, _Tp, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _Tp first_argument_type
first_argument_type is the type of the first argument typedef bool result_type
result_type is the return type typedef _Tp second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>constexpr bool operator() (const _Tp &amp;__x, const _Tp &amp;__y) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::logical_and&lt; _Tp &gt;&quot;One of the <b>Boolean operations functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Tp <b>std::binary_function</b>&lt; _Tp, _Tp, bool &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef bool <b>std::binary_function</b>&lt; _Tp, _Tp, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _Tp <b>std::binary_function</b>&lt; _Tp, _Tp, bool &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
