---
title: "__gnu_cxx::constant_binary_fun(3)"
name: "__gnu_cxx-constant_binary_fun"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-constant_binary_fun/"
description: "__gnu_cxx::constant_binary_fun< _Result, _Arg1, _Arg2 > – An SGI extension ."
---

<p>__gnu_cxx::constant_binary_fun&lt; _Result, _Arg1, _Arg2 &gt; – An <b>SGI extension </b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Arg1 first_argument_type
typedef _Result result_type
typedef _Arg2 second_argument_type</code></pre><h3>Public Member Functions</h3><p>constant_binary_fun (const _Result &amp;__v) const result_type &amp; operator() (const _Arg1 &amp;, const _Arg2 &amp;) const</p><h3>Public Attributes</h3><p>_Result _M_val</p><h2>Detailed Description</h2> <h3>template&lt;class _Result, class _Arg1 = _Result, class _Arg2 = _Arg1&gt;</h3>
<p>struct __gnu_cxx::constant_binary_fun&lt; _Result, _Arg1, _Arg2 &gt;&quot;An <b>SGI extension </b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
