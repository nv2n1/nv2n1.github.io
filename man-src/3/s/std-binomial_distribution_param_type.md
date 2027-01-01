---
title: "std::binomial_distribution_param_type(3)"
name: "std-binomial_distribution_param_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-binomial_distribution_param_type/"
description: "std::binomial_distribution< _IntType >::param_type"
---

<p>std::binomial_distribution&lt; _IntType &gt;::param_type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef binomial_distribution&lt; _IntType &gt; distribution_type</code></pre><h3>Public Member Functions</h3><p>param_type (_IntType __t, double __p=0.5) double p () const _IntType t () const</p><h3>Friends</h3><pre><code>class binomial_distribution&lt; _IntType &gt;
bool operator!= (const param_type &amp;__p1, const param_type &amp;__p2)
bool operator== (const param_type &amp;__p1, const param_type &amp;__p2)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>struct std::binomial_distribution&lt; _IntType &gt;::param_type&quot;Parameter type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
