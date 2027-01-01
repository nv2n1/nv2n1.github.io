---
title: "std::gamma_distribution(3)"
name: "std-gamma_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-gamma_distribution/"
description: "std::gamma_distribution< _RealType > – A gamma continuous distribution for random numbers."
---

<p>std::gamma_distribution&lt; _RealType &gt; – A gamma continuous distribution for random numbers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _RealType result_type</code></pre><h3>Public Member Functions</h3><p>gamma_distribution () Constructs a gamma distribution with parameters 1 and 1. gamma_distribution (_RealType __alpha_val, _RealType __beta_val=_RealType(1)) Constructs a gamma distribution with parameters $ lpha$ and $ gamma_distribution (const param_type &amp;__p) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) _RealType alpha () const Returns the $ lpha$ of the distribution. _RealType beta () const Returns the $ distribution. result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::gamma_distribution&lt; _RealType1 &gt; &amp;__x) Inserts a gamma_distribution random number distribution __x into the output stream __os. bool operator== (const gamma_distribution &amp;__d1, const gamma_distribution &amp;__d2) Return true if two gamma distributions have the same parameters and the sequences that would be generated are equal. template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::gamma_distribution&lt; _RealType1 &gt; &amp;__x) Extracts a gamma_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>class std::gamma_distribution&lt; _RealType &gt;&quot;A gamma continuous distribution for random numbers.</p>
<p>The formula for the gamma probability density function is: p(x|lpha,ac{1}{ <br/> (x/^{-x/ ]</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RealType = double&gt; typedef _RealType <b>std::gamma_distribution</b>&lt; _RealType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RealType = double&gt; <b>std::gamma_distribution</b>&lt; _RealType &gt;::gamma_distribution () [inline]</h3>
<p>Constructs a gamma distribution with parameters 1 and 1.</p> <h3>template&lt;typename _RealType = double&gt; <b>std::gamma_distribution</b>&lt; _RealType &gt;::gamma_distribution (_RealType __alpha_val, _RealType __beta_val = _RealType(1)) [inline], [explicit]</h3>
<p>Constructs a gamma distribution with parameters $lpha$ and $</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::gamma_distribution</b>&lt; _RealType &gt;::alpha () const [inline]</h3>
<p>Returns the $lpha$ of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::gamma_distribution</b>&lt; _RealType &gt;::beta () const [inline]</h3>
<p>Returns the $ distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::gamma_distribution</b>&lt; _RealType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::gamma_distribution</b>&lt; _RealType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::gamma_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _RealType&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>gamma_distribution</b>&lt; _RealType &gt;<b>::result_type</b> <b>std::gamma_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng, const <b>param_type</b> &amp; __param)</h3>
<p>Marsaglia, G. and Tsang, W. W. &quot;A Simple Method for Generating Gamma Variables&quot; ACM Transactions on Mathematical Software, 26, 3, 363-372, 2000.</p>
<p>References <b>std::log()</b>, and <b>std::pow()</b>.</p> <h3>template&lt;typename _RealType = double&gt; <b>param_type</b> <b>std::gamma_distribution</b>&lt; _RealType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::gamma_distribution</b>&lt; _RealType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::gamma_distribution</b>&lt; _RealType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::gamma_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a gamma_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A gamma_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RealType = double&gt; bool operator== (const <b>gamma_distribution</b>&lt; _RealType &gt; &amp; __d1, const <b>gamma_distribution</b>&lt; _RealType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two gamma distributions have the same parameters and the sequences that would be generated are equal.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::gamma_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a gamma_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A gamma_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
