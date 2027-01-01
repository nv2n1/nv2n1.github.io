---
title: "std::gamma_distribution_param_type(3)"
name: "std-gamma_distribution_param_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-gamma_distribution_param_type/"
description: "std::gamma_distribution< _RealType >::param_type"
---

<p>std::gamma_distribution&lt; _RealType &gt;::param_type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef gamma_distribution&lt; _RealType &gt; distribution_type</code></pre><h3>Public Member Functions</h3><p>param_type (_RealType __alpha_val, _RealType __beta_val=_RealType(1)) _RealType alpha () const _RealType beta () const</p><h3>Friends</h3><pre><code>class gamma_distribution&lt; _RealType &gt;
bool operator!= (const param_type &amp;__p1, const param_type &amp;__p2)
bool operator== (const param_type &amp;__p1, const param_type &amp;__p2)</code></pre><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>struct std::gamma_distribution&lt; _RealType &gt;::param_type&quot;Parameter type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
