---
title: "std::const_mem_fun1_t(3)"
name: "std-const_mem_fun1_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-const_mem_fun1_t/"
description: "std::const_mem_fun1_t< _Ret, _Tp, _Arg > – One of the adaptors for member pointers."
---

<p>std::const_mem_fun1_t&lt; _Ret, _Tp, _Arg &gt; – One of the <b>adaptors for member pointers</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::binary_function&lt; const _Tp *, _Arg, _Ret &gt;.</p><h3>Public Types</h3><pre><code>typedef const _Tp * first_argument_type
first_argument_type is the type of the first argument typedef _Ret result_type
result_type is the return type typedef _Arg second_argument_type
second_argument_type is the type of the second argument</code></pre><h3>Public Member Functions</h3><p>const_mem_fun1_t (_Ret(_Tp::*__pf)(_Arg) const) _Ret operator() (const _Tp *__p, _Arg __x) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Ret, typename _Tp, typename _Arg&gt;</h3>
<p>class std::const_mem_fun1_t&lt; _Ret, _Tp, _Arg &gt;&quot;One of the <b>adaptors for member pointers</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef const _Tp * <b>std::binary_function</b>&lt; const _Tp *, _Arg, _Ret &gt;::first_argument_type [inherited]</h3>
<p>first_argument_type is the type of the first argument</p> <h3>typedef _Ret <b>std::binary_function</b>&lt; const _Tp *, _Arg, _Ret &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p> <h3>typedef _Arg <b>std::binary_function</b>&lt; const _Tp *, _Arg, _Ret &gt;::second_argument_type [inherited]</h3>
<p>second_argument_type is the type of the second argument</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
