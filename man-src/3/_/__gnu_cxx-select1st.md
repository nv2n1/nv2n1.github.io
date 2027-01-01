---
title: "__gnu_cxx::select1st(3)"
name: "__gnu_cxx-select1st"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_cxx-select1st/"
description: "__gnu_cxx::select1st< _Pair > – An SGI extension ."
---

<p>__gnu_cxx::select1st&lt; _Pair &gt; – An <b>SGI extension </b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;functional&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _Pair argument_type
argument_type is the type of the argument typedef _Pair::first_type result_type
result_type is the return type</code></pre><h3>Public Member Functions</h3><p>_Pair::first_type &amp; operator() (_Pair &amp;__x) const template&lt;typename _Pair2&gt; _Pair2::first_type &amp; operator() (_Pair2 &amp;__x) const const _Pair::first_type &amp; operator() (const _Pair &amp;__x) const template&lt;typename _Pair2&gt; const _Pair2::first_type &amp; operator() (const _Pair2 &amp;__x) const</p><h2>Detailed Description</h2> <h3>template&lt;class _Pair&gt;</h3>
<p>struct __gnu_cxx::select1st&lt; _Pair &gt;&quot;An <b>SGI extension </b>.</p> <h2>Member Typedef Documentation</h2> <h3>typedef _Pair <b>std::unary_function</b>&lt; _Pair, _Pair::first_type &gt;::argument_type [inherited]</h3>
<p>argument_type is the type of the argument</p> <h3>typedef _Pair::first_type <b>std::unary_function</b>&lt; _Pair, _Pair::first_type &gt;::result_type [inherited]</h3>
<p>result_type is the return type</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
