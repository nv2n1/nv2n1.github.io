---
title: "std::bernoulli_distribution(3)"
name: "std-bernoulli_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-bernoulli_distribution/"
description: "std::bernoulli_distribution – A Bernoulli random number distribution."
---

<p>std::bernoulli_distribution – A Bernoulli random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef bool result_type</code></pre><h3>Public Member Functions</h3><p>bernoulli_distribution () Constructs a Bernoulli distribution with likelihood 0.5. bernoulli_distribution (const param_type &amp;__p) bernoulli_distribution (double __p) Constructs a Bernoulli distribution with likelihood p. template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) double p () const Returns the p parameter of the distribution. param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>bool operator== (const bernoulli_distribution &amp;__d1, const bernoulli_distribution &amp;__d2) Return true if two Bernoulli distributions have the same parameters.</p><h2>Detailed Description</h2>
<p>A Bernoulli random number distribution.</p>
<p>Generates a sequence of true and false values with likelihood $p$ that true will come up and $(1 - p)$ that false will appear.</p> <h2>Member Typedef Documentation</h2> <h3>typedef bool <b>std::bernoulli_distribution::result_type</b></h3>
<p>The type of the range of the distribution.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>std::bernoulli_distribution::bernoulli_distribution () [inline]</h3>
<p>Constructs a Bernoulli distribution with likelihood 0.5.</p>
<p>References <b>bernoulli_distribution()</b>.</p>
<p>Referenced by <b>bernoulli_distribution()</b>, and <b>operator==</b>.</p> <h3>std::bernoulli_distribution::bernoulli_distribution (double __p) [inline], [explicit]</h3>
<p>Constructs a Bernoulli distribution with likelihood p.</p>
<p><b>Parameters</b></p>
<p><i>__p</i> [IN] The likelihood of a true result being returned. Must be in the interval $[0, 1]$.</p> <h2>Member Function Documentation</h2> <h3><b>result_type</b> std::bernoulli_distribution::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p>
<p>References <b>std::numeric_limits&lt; _Tp &gt;::max()</b>.</p> <h3><b>result_type</b> std::bernoulli_distribution::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p>
<p>References <b>std::numeric_limits&lt; _Tp &gt;::min()</b>.</p> <h3>template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> std::bernoulli_distribution::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>References <b>operator()()</b>.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>double std::bernoulli_distribution::p () const [inline]</h3>
<p>Returns the p parameter of the distribution.</p> <h3><b>param_type</b> std::bernoulli_distribution::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p>
<p>Referenced by <b>std::operator&gt;&gt;()</b>.</p> <h3>void std::bernoulli_distribution::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>void std::bernoulli_distribution::reset () [inline]</h3>
<p>Resets the distribution state. Does nothing for a Bernoulli distribution.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>bool operator== (const <b>bernoulli_distribution</b> &amp; __d1, const <b>bernoulli_distribution</b> &amp; __d2) [friend]</h3>
<p>Return true if two Bernoulli distributions have the same parameters.</p>
<p>References <b>bernoulli_distribution()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
