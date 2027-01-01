---
title: "std::logical_not(3)"
name: "std-logical_not"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-logical_not/"
description: "std::logical_not< _Tp > – One of the Boolean operations functors."
---

<p>std::logical_not&lt; _Tp &gt; – One of the <b>Boolean operations functors</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::unary_function&lt; _Tp, bool &gt;.</p><h3>Public Types</h3><pre><code>typedef _Tp argument_type
argument_type is the type of the argument typedef bool result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>constexpr bool operator() (const _Tp &amp;__x) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Tp&gt;</h3>
<p>struct std::logical_not&lt; _Tp &gt;&quot;One of the <b>Boolean operations functors</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Tp <b>std::unary_function</b>&lt; _Tp, bool &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef bool <b>std::unary_function</b>&lt; _Tp, bool &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
