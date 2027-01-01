---
title: "std::poisson_distribution(3)"
name: "std-poisson_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-poisson_distribution/"
description: "std::poisson_distribution< _IntType > – A discrete Poisson random number distribution."
---

<p>std::poisson_distribution&lt; _IntType &gt; – A discrete Poisson random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _IntType result_type</code></pre><h3>Public Member Functions</h3><p>poisson_distribution (const param_type &amp;__p) poisson_distribution (double __mean) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) result_type max () const Returns the least upper bound value of the distribution. double mean () const Returns the distribution parameter mean. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::poisson_distribution&lt; _IntType1 &gt; &amp;__x) Inserts a poisson_distribution random number distribution __x into the output stream __os. bool operator== (const poisson_distribution &amp;__d1, const poisson_distribution &amp;__d2) Return true if two Poisson distributions have the same parameters and the sequences that would be generated are equal. template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::poisson_distribution&lt; _IntType1 &gt; &amp;__x) Extracts a poisson_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>class std::poisson_distribution&lt; _IntType &gt;&quot;A discrete Poisson random number distribution.</p>
<p>The formula for the Poisson probability density function is $p(i|) = ac{^i}{i!} e^{-}$ where $$ is the parameter of the distribution.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _IntType = int&gt; typedef _IntType <b>std::poisson_distribution</b>&lt; _IntType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::poisson_distribution</b>&lt; _IntType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; double <b>std::poisson_distribution</b>&lt; _IntType &gt;::mean () const [inline]</h3>
<p>Returns the distribution parameter mean.</p> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::poisson_distribution</b>&lt; _IntType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::poisson_distribution</b>&lt; _IntType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _IntType&gt; template&lt;typename _UniformRandomNumberGenerator&gt; poisson_distribution&lt; _IntType &gt;<b>::result_type</b> <b>std::poisson_distribution</b>&lt; _IntType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng, const <b>param_type</b> &amp; __param)</h3>
<p>A rejection algorithm when mean &gt;= 12 and a simple method based upon the multiplication of uniform random variates otherwise. NB: The former is available only if _GLIBCXX_USE_C99_MATH_TR1 is defined.</p>

<p>Reference: Devroye, L. Non-Uniform Random Variates Generation. Springer-Verlag, New York, 1986, Ch. X, Sects. 3.3 &amp; 3.4 (+ Errata!).</p>
<p>References <b>std::abs()</b>, <b>std::numeric_limits&lt; _Tp &gt;::epsilon()</b>, <b>std::log()</b>, and <b>std::numeric_limits&lt; _Tp &gt;::max()</b>.</p> <h3>template&lt;typename _IntType = int&gt; <b>param_type</b> <b>std::poisson_distribution</b>&lt; _IntType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::poisson_distribution</b>&lt; _IntType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::poisson_distribution</b>&lt; _IntType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::poisson_distribution</b>&lt; _IntType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a poisson_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A poisson_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _IntType = int&gt; bool operator== (const poisson_distribution&lt; _IntType &gt; &amp; __d1, const poisson_distribution&lt; _IntType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two Poisson distributions have the same parameters and the sequences that would be generated are equal.</p> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::poisson_distribution</b>&lt; _IntType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a poisson_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A poisson_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
