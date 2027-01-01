---
title: "std::negative_binomial_distribution(3)"
name: "std-negative_binomial_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-negative_binomial_distribution/"
description: "std::negative_binomial_distribution< _IntType > – A negative_binomial_distribution random number distribution."
---

<p>std::negative_binomial_distribution&lt; _IntType &gt; – A negative_binomial_distribution random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _IntType result_type</code></pre><h3>Public Member Functions</h3><p>negative_binomial_distribution (_IntType __k, double __p=0.5) negative_binomial_distribution (const param_type &amp;__p) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) _IntType k () const Return the $k$ parameter of the distribution. result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) double p () const Return the $p$ parameter of the distribution. param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::negative_binomial_distribution&lt; _IntType1 &gt; &amp;__x) Inserts a negative_binomial_distribution random number distribution __x into the output stream __os. bool operator== (const negative_binomial_distribution &amp;__d1, const negative_binomial_distribution &amp;__d2) Return true if two negative binomial distributions have the same parameters and the sequences that would be generated are equal. template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::negative_binomial_distribution&lt; _IntType1 &gt; &amp;__x) Extracts a negative_binomial_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _IntType = int&gt;</h3>
<p>class std::negative_binomial_distribution&lt; _IntType &gt;&quot;A negative_binomial_distribution random number distribution.</p>
<p>The formula for the negative binomial probability mass function is $p(i) = } p^i (1 - p)^{t - i}$ where $t$ and $p$ are the parameters of the distribution.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _IntType = int&gt; typedef _IntType <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _IntType = int&gt; _IntType <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::k () const [inline]</h3>
<p>Return the $k$ parameter of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; <b>result_type</b> <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _IntType&gt; template&lt;typename _UniformRandomNumberGenerator&gt; negative_binomial_distribution&lt; _IntType &gt;<b>::result_type</b> <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng)</h3>
<p>Generating functions.</p> <h3>template&lt;typename _IntType = int&gt; double <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::p () const [inline]</h3>
<p>Return the $p$ parameter of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; <b>param_type</b> <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _IntType = int&gt; void <b>std::negative_binomial_distribution</b>&lt; _IntType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::negative_binomial_distribution</b>&lt; _IntType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a negative_binomial_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A negative_binomial_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _IntType = int&gt; bool operator== (const negative_binomial_distribution&lt; _IntType &gt; &amp; __d1, const negative_binomial_distribution&lt; _IntType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two negative binomial distributions have the same parameters and the sequences that would be generated are equal.</p> <h3>template&lt;typename _IntType = int&gt; template&lt;typename _IntType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::negative_binomial_distribution</b>&lt; _IntType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a negative_binomial_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A negative_binomial_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
