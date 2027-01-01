---
title: "std::discrete_distribution_param_type(3)"
name: "std-discrete_distribution_param_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-discrete_distribution_param_type/"
description: "std::discrete_distribution< _IntType >::param_type"
---

<p>std::discrete_distribution&lt; _IntType &gt;::param_type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef discrete_distribution&lt; _IntType &gt; distribution_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _InputIterator&gt; param_type (_InputIterator __wbegin, _InputIterator __wend) param_type (const param_type &amp;)=default param_type (initializer_list&lt; double &gt; __wil) template&lt;typename _Func&gt; param_type (size_t __nw, double __xmin, double __xmax, _Func __fw) param_type &amp; operator= (const param_type &amp;)=default std::vector&lt; double &gt; probabilities () const</p><h3>Friends</h3><pre><code>class discrete_distribution&lt; _IntType &gt;
bool operator!= (const param_type &amp;__p1, const param_type &amp;__p2)
bool operator== (const param_type &amp;__p1, const param_type &amp;__p2)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>struct std::discrete_distribution&lt; _IntType &gt;::param_type&quot;Parameter type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
