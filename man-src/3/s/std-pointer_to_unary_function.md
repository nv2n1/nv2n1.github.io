---
title: "std::pointer_to_unary_function(3)"
name: "std-pointer_to_unary_function"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-pointer_to_unary_function/"
description: "std::pointer_to_unary_function< _Arg, _Result > – One of the adaptors for function pointers."
---

<p>std::pointer_to_unary_function&lt; _Arg, _Result &gt; – One of the <b>adaptors for function pointers</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::unary_function&lt; _Arg, _Result &gt;.</p><h3>Public Types</h3><pre><code>typedef _Arg argument_type
argument_type is the type of the argument typedef _Result result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>pointer_to_unary_function (_Result(*__x)(_Arg)) _Result operator() (_Arg __x) const</p><h3>Protected Attributes</h3><pre><code>_Result(* _M_ptr )(_Arg)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _Arg, typename _Result&gt;</h3>
<p>class std::pointer_to_unary_function&lt; _Arg, _Result &gt;&quot;One of the <b>adaptors for function pointers</b>.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _Arg, typename _Result&gt; typedef _Arg <b>std::unary_function</b>&lt; _Arg, _Result &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>template&lt;typename _Arg, typename _Result&gt; typedef _Result <b>std::unary_function</b>&lt; _Arg, _Result &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
