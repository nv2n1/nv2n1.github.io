---
title: "std::binary_function(3)"
name: "std-binary_function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-binary_function/"
description: "std::binary_function< _Arg1, _Arg2, _Result >"
---

<p>std::binary_function&lt; _Arg1, _Arg2, _Result &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherited by , , , , std::divides&lt; void &gt;, std::equal_to&lt; Key &gt;, std::equal_to&lt; void &gt;, std::greater&lt; void &gt;, std::greater_equal&lt; void &gt;, std::less&lt; void &gt;, std::less_equal&lt; void &gt;, std::logical_and&lt; void &gt;, std::logical_or&lt; void &gt;, std::minus&lt; void &gt;, std::modulus&lt; void &gt;, std::multiplies&lt; void &gt;, and std::not_equal_to&lt; void &gt;.</p><h3>Public Types</h3><pre><code>typedef _Arg1 first_argument_type
first_argument_type is the type of the first argument typedef _Result result_type
result_type is the return type typedef _Arg2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt;</h3>
<p>struct std::binary_function&lt; _Arg1, _Arg2, _Result &gt;&quot;Helper for defining adaptable binary function objects.</p>
<p><b>Deprecated</b></p>
<p>Deprecated in C++11, no longer in the standard since C++17.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg1 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::first_argument_type</h3>
<p>first_argument_type is the type of the first argument</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Result <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::result_type</h3>
<p>result_type is the return type</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg2 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::second_argument_type</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
