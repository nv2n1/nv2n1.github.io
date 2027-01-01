---
title: "std::normal_distribution(3)"
name: "std-normal_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-normal_distribution/"
description: "std::normal_distribution< _RealType > – A normal continuous distribution for random numbers."
---

<p>std::normal_distribution&lt; _RealType &gt; – A normal continuous distribution for random numbers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _RealType result_type</code></pre><h3>Public Member Functions</h3><p>normal_distribution (const param_type &amp;__p) normal_distribution (result_type __mean, result_type __stddev=result_type(1)) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) result_type max () const Returns the least upper bound value of the distribution. _RealType mean () const Returns the mean of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state. _RealType stddev () const Returns the standard deviation of the distribution.</p><h3>Friends</h3><p>template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::normal_distribution&lt; _RealType1 &gt; &amp;__x) Inserts a normal_distribution random number distribution __x into the output stream __os. template&lt;typename _RealType1&gt; bool operator== (const std::normal_distribution&lt; _RealType1 &gt; &amp;__d1, const std::normal_distribution&lt; _RealType1 &gt; &amp;__d2) Return true if two normal distributions have the same parameters and the sequences that would be generated are equal. template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::normal_distribution&lt; _RealType1 &gt; &amp;__x) Extracts a normal_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>class std::normal_distribution&lt; _RealType &gt;&quot;A normal continuous distribution for random numbers.</p>
<p>The formula for the normal probability density function is p(x|,gma) = ac{1}{gma rt{2 i}} <br/> <br/> e^{- ac{{x - }^ {2}}{2 gma ^ {2}} } ]</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RealType = double&gt; typedef _RealType <b>std::normal_distribution</b>&lt; _RealType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RealType = double&gt; <b>std::normal_distribution</b>&lt; _RealType &gt;::normal_distribution (<b>result_type</b> __mean, <b>result_type</b> __stddev = <b>result_type</b>(1)<b>)</b> [inline]<b>, </b> [explicit]<b></b></h3>
<p>Constructs a normal distribution with parameters $mean$ and standard deviation.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::normal_distribution</b>&lt; _RealType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::normal_distribution</b>&lt; _RealType &gt;::mean () const [inline]</h3>
<p>Returns the mean of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::normal_distribution</b>&lt; _RealType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::normal_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _RealType&gt; template&lt;typename _UniformRandomNumberGenerator&gt; normal_distribution&lt; _RealType &gt;<b>::result_type</b> <b>std::normal_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng, const <b>param_type</b> &amp; __param)</h3>
<p>Polar method due to Marsaglia.</p>

<p>Devroye, L. Non-Uniform Random Variates Generation. Springer-Verlag, New York, 1986, Ch. V, Sect. 4.4.</p>
<p>References <b>std::log()</b>, and <b>std::sqrt()</b>.</p> <h3>template&lt;typename _RealType = double&gt; <b>param_type</b> <b>std::normal_distribution</b>&lt; _RealType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::normal_distribution</b>&lt; _RealType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::normal_distribution</b>&lt; _RealType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h3>template&lt;typename _RealType = double&gt; _RealType <b>std::normal_distribution</b>&lt; _RealType &gt;::stddev () const [inline]</h3>
<p>Returns the standard deviation of the distribution.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::normal_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a normal_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A normal_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1&gt; bool operator== (const <b>std::normal_distribution</b>&lt; _RealType1 &gt; &amp; __d1, const <b>std::normal_distribution</b>&lt; _RealType1 &gt; &amp; __d2) [friend]</h3>
<p>Return true if two normal distributions have the same parameters and the sequences that would be generated are equal.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::normal_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a normal_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A normal_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
