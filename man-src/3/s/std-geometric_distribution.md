---
title: "std::geometric_distribution(3)"
name: "std-geometric_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-geometric_distribution/"
description: "std::geometric_distribution< _IntType > – A discrete geometric random number distribution."
---

<p>std::geometric_distribution&lt; _IntType &gt; – A discrete geometric random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _IntType result_type</code></pre><h3>Public Member Functions</h3><p>geometric_distribution (const param_type &amp;__p) geometric_distribution (double __p) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) double p () const Returns the distribution parameter p. param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>bool operator== (const geometric_distribution &amp;__d1, const geometric_distribution &amp;__d2) Return true if two geometric distributions have the same parameters.</p><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>class std::geometric_distribution&lt; _IntType &gt;&quot;A discrete geometric random number distribution.</p>
<p>The formula for the geometric probability density function is $p(i|p) = p(1 - p)^{i}$ where $p$ is the parameter of the distribution.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _IntType = int&gt; typedef _IntType <b>std::geometric_distribution</b>&lt; _IntType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::geometric_distribution</b>&lt; _IntType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::geometric_distribution</b>&lt; _IntType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::geometric_distribution</b>&lt; _IntType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _IntType = int&gt; double <b>std::geometric_distribution</b>&lt; _IntType &gt;::p () const [inline]</h3>
<p>Returns the distribution parameter p.</p> <h3>template&lt;typename _IntType = int&gt; <b>param_type</b> <b>std::geometric_distribution</b>&lt; _IntType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p>
<p>Referenced by <b>std::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::geometric_distribution</b>&lt; _IntType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::geometric_distribution</b>&lt; _IntType &gt;::reset () [inline]</h3>
<p>Resets the distribution state. Does nothing for the geometric distribution.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _IntType = int&gt; bool operator== (const geometric_distribution&lt; _IntType &gt; &amp; __d1, const geometric_distribution&lt; _IntType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two geometric distributions have the same parameters.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
