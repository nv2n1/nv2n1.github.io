---
title: "std::uniform_int_distribution(3)"
name: "std-uniform_int_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-uniform_int_distribution/"
description: "std::uniform_int_distribution< _IntType > – Uniform discrete distribution for random numbers. A discrete random distribution on the range $[min, max]$ with equal probability throughout the range."
---

<p>std::uniform_int_distribution&lt; _IntType &gt; – Uniform discrete distribution for random numbers. A discrete random distribution on the range $[min, max]$ with equal probability throughout the range.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uniform_int_dist.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _IntType result_type</code></pre><h3>Public Member Functions</h3><p>uniform_int_distribution () Constructs a uniform distribution object. uniform_int_distribution (_IntType __a, _IntType __b=__gnu_cxx::__int_traits&lt; _IntType &gt;::__max) Constructs a uniform distribution object. uniform_int_distribution (const param_type &amp;__p) template&lt;typename _ForwardIterator, typename _UniformRandomBitGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomBitGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomBitGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomBitGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomBitGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomBitGenerator &amp;__urng, const param_type &amp;__p) result_type a () const result_type b () const result_type max () const Returns the inclusive upper bound of the distribution range. result_type min () const Returns the inclusive lower bound of the distribution range. template&lt;typename _UniformRandomBitGenerator&gt; result_type operator() (_UniformRandomBitGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomBitGenerator&gt; result_type operator() (_UniformRandomBitGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>bool operator== (const uniform_int_distribution &amp;__d1, const uniform_int_distribution &amp;__d2) Return true if two uniform integer distributions have the same parameters.</p><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>class std::uniform_int_distribution&lt; _IntType &gt;&quot;Uniform discrete distribution for random numbers. A discrete random distribution on the range $[min, max]$ with equal probability throughout the range.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _IntType = int&gt; typedef _IntType <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _IntType = int&gt; <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::uniform_int_distribution () [inline]</h3>
<p>Constructs a uniform distribution object.</p> <h3>template&lt;typename _IntType = int&gt; <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::uniform_int_distribution (_IntType __a, _IntType __b = <b>__gnu_cxx::__int_traits</b>&lt;_IntType&gt;::__max<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructs a uniform distribution object.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::max () const [inline]</h3>
<p>Returns the inclusive upper bound of the distribution range.</p> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::min () const [inline]</h3>
<p>Returns the inclusive lower bound of the distribution range.</p> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _UniformRandomBitGenerator&gt; <b>result_type</b> <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::operator() (_UniformRandomBitGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _IntType = int&gt; <b>param_type</b> <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p>
<p>Referenced by <b>std::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::uniform_int_distribution</b>&lt; _IntType &gt;::reset () [inline]</h3>
<p>Resets the distribution state. Does nothing for the uniform integer distribution.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _IntType = int&gt; bool operator== (const <b>uniform_int_distribution</b>&lt; _IntType &gt; &amp; __d1, const <b>uniform_int_distribution</b>&lt; _IntType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two uniform integer distributions have the same parameters.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
