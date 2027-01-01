---
title: "std::const_mem_fun_t(3)"
name: "std-const_mem_fun_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-const_mem_fun_t/"
description: "std::const_mem_fun_t< _Ret, _Tp > – One of the adaptors for member pointers."
---

<p>std::const_mem_fun_t&lt; _Ret, _Tp &gt; – One of the <b>adaptors for member pointers</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stl_function.h&gt;</code></pre><p>Inherits std::unary_function&lt; const _Tp *, _Ret &gt;.</p><h3>Public Types</h3><pre><code>typedef const _Tp * argument_type
argument_type is the type of the argument typedef _Ret result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>const_mem_fun_t (_Ret(_Tp::*__pf)() const) _Ret operator() (const _Tp *__p) const</p><h2>Detailed Description</h2> <h3>template&lt;typename _Ret, typename _Tp&gt;</h3>
<p>class std::const_mem_fun_t&lt; _Ret, _Tp &gt;&quot;One of the <b>adaptors for member pointers</b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef const _Tp * <b>std::unary_function</b>&lt; const _Tp *, _Ret &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef _Ret <b>std::unary_function</b>&lt; const _Tp *, _Ret &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
