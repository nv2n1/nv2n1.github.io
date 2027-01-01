---
title: "std::weibull_distribution(3)"
name: "std-weibull_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-weibull_distribution/"
description: "std::weibull_distribution< _RealType > – A weibull_distribution random number distribution."
---

<p>std::weibull_distribution&lt; _RealType &gt; – A weibull_distribution random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _RealType result_type</code></pre><h3>Public Member Functions</h3><p>weibull_distribution (_RealType __a, _RealType __b=_RealType(1)) weibull_distribution (const param_type &amp;__p) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) _RealType a () const Return the $a$ parameter of the distribution. _RealType b () const Return the $b$ parameter of the distribution. result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>bool operator== (const weibull_distribution &amp;__d1, const weibull_distribution &amp;__d2) Return true if two Weibull distributions have the same parameters.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>class std::weibull_distribution&lt; _RealType &gt;&quot;A weibull_distribution random number distribution.</p>
<p>The formula for the normal probability density function is: p(x|lpha,ac{lpha}{ac{x}{ <br/> \xp{(-(ac{x}{ ]</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RealType = double&gt; typedef _RealType <b>std::weibull_distribution</b>&lt; _RealType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::weibull_distribution</b>&lt; _RealType &gt;::a () const [inline]</h3>
<p>Return the $a$ parameter of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::weibull_distribution</b>&lt; _RealType &gt;::b () const [inline]</h3>
<p>Return the $b$ parameter of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::weibull_distribution</b>&lt; _RealType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::weibull_distribution</b>&lt; _RealType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::weibull_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _RealType = double&gt; <b>param_type</b> <b>std::weibull_distribution</b>&lt; _RealType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p>
<p>Referenced by <b>std::operator&gt;&gt;()</b>.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::weibull_distribution</b>&lt; _RealType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::weibull_distribution</b>&lt; _RealType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RealType = double&gt; bool operator== (const weibull_distribution&lt; _RealType &gt; &amp; __d1, const weibull_distribution&lt; _RealType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two Weibull distributions have the same parameters.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
