---
title: "std::pointer_to_binary_function(3)"
name: "std-pointer_to_binary_function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pointer_to_binary_function/"
description: "std::pointer_to_binary_function< _Arg1, _Arg2, _Result > – One of the adaptors for function pointers."
---

<p>std::pointer_to_binary_function&lt; _Arg1, _Arg2, _Result &gt; – One of the <b>adaptors for function pointers</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::binary_function&lt; _Arg1, _Arg2, _Result &gt;.</p><h3>Public Types</h3><pre><code>typedef _Arg1 first_argument_type
first_argument_type is the type of the first argument typedef _Result result_type
result_type is the return type typedef _Arg2 second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>pointer_to_binary_function (_Result(*__x)(_Arg1, _Arg2)) _Result operator() (_Arg1 __x, _Arg2 __y) const</p><h3>Protected Attributes</h3><pre><code>_Result(* _M_ptr )(_Arg1, _Arg2)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt;</h3>
<p>class std::pointer_to_binary_function&lt; _Arg1, _Arg2, _Result &gt;&quot;One of the <b>adaptors for function pointers</b>.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg1 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Result <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>template&lt;typename _Arg1, typename _Arg2, typename _Result&gt; typedef _Arg2 <b>std::binary_function</b>&lt; _Arg1, _Arg2, _Result &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
