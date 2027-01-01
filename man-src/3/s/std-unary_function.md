---
title: "std::unary_function(3)"
name: "std-unary_function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-unary_function/"
description: "std::unary_function< _Arg, _Result >"
---

<p>std::unary_function&lt; _Arg, _Result &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherited by , std::logical_not&lt; void &gt;, and std::negate&lt; void &gt;.</p><h3>Public Types</h3><pre><code>typedef _Arg argument_type
argument_type is the type of the argument typedef _Result result_type
result_type is the return type</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Arg, typename _Result&gt;</h3>
<p>struct std::unary_function&lt; _Arg, _Result &gt;&quot;Helper for defining adaptable unary function objects.</p>
<p><b>Deprecated</b></p>
<p>Deprecated in C++11, no longer in the standard since C++17.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Arg, typename _Result&gt; typedef _Arg <b>std::unary_function</b>&lt; _Arg, _Result &gt;::argument_type</h3>
<p>argument_type is the type of the argument</p> <h3>template&lt;typename _Arg, typename _Result&gt; typedef _Result <b>std::unary_function</b>&lt; _Arg, _Result &gt;::result_type</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
