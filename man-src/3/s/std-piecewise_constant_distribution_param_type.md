---
title: "std::piecewise_constant_distribution_param_type(3)"
name: "std-piecewise_constant_distribution_param_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-piecewise_constant_distribution_param_type/"
description: "std::piecewise_constant_distribution< _RealType >::param_type"
---

<p>std::piecewise_constant_distribution&lt; _RealType &gt;::param_type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef piecewise_constant_distribution&lt; _RealType &gt; distribution_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _InputIteratorB, typename _InputIteratorW&gt; param_type (_InputIteratorB __bfirst, _InputIteratorB __bend, _InputIteratorW __wbegin) param_type (const param_type &amp;)=default template&lt;typename _Func&gt; param_type (initializer_list&lt; _RealType &gt; __bi, _Func __fw) template&lt;typename _Func&gt; param_type (size_t __nw, _RealType __xmin, _RealType __xmax, _Func __fw) std::vector&lt; double &gt; densities () const std::vector&lt; _RealType &gt; intervals () const param_type &amp; operator= (const param_type &amp;)=default</p><h3>Friends</h3><p>bool operator!= (const param_type &amp;__p1, const param_type &amp;__p2) bool operator== (const param_type &amp;__p1, const param_type &amp;__p2) class piecewise_constant_distribution&lt; _RealType &gt;</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>struct std::piecewise_constant_distribution&lt; _RealType &gt;::param_type&quot;Parameter type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
