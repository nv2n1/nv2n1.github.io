---
title: "std::piecewise_constant_distribution(3)"
name: "std-piecewise_constant_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-piecewise_constant_distribution/"
description: "std::piecewise_constant_distribution< _RealType > – A piecewise_constant_distribution random number distribution."
---

<p>std::piecewise_constant_distribution&lt; _RealType &gt; – A piecewise_constant_distribution random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _RealType result_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _InputIteratorB, typename _InputIteratorW&gt; piecewise_constant_distribution (_InputIteratorB __bfirst, _InputIteratorB __bend, _InputIteratorW __wbegin) piecewise_constant_distribution (const param_type &amp;__p) template&lt;typename _Func&gt; piecewise_constant_distribution (initializer_list&lt; _RealType &gt; __bl, _Func __fw) template&lt;typename _Func&gt; piecewise_constant_distribution (size_t __nw, _RealType __xmin, _RealType __xmax, _Func __fw) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) std::vector&lt; double &gt; densities () const Returns a vector of the probability densities. std::vector&lt; _RealType &gt; intervals () const Returns a vector of the intervals. result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::piecewise_constant_distribution&lt; _RealType1 &gt; &amp;__x) Inserts a piecewise_constant_distribution random number distribution __x into the output stream __os. bool operator== (const piecewise_constant_distribution &amp;__d1, const piecewise_constant_distribution &amp;__d2) Return true if two piecewise constant distributions have the same parameters. template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::piecewise_constant_distribution&lt; _RealType1 &gt; &amp;__x) Extracts a piecewise_constant_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>class std::piecewise_constant_distribution&lt; _RealType &gt;&quot;A piecewise_constant_distribution random number distribution.</p>
<p>The formula for the piecewise constant probability mass function is</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RealType = double&gt; typedef _RealType <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RealType = double&gt; <b>std::vector</b>&lt; double &gt; <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::densities () const [inline]</h3>
<p>Returns a vector of the probability densities.</p> <h3>template&lt;typename _RealType = double&gt; <b>std::vector</b>&lt; _RealType &gt; <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::intervals () const [inline]</h3>
<p>Returns a vector of the intervals.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p>
<p>Referenced by <b>operator()()</b>.</p> <h3>template&lt;typename _RealType = double&gt; <b>param_type</b> <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::piecewise_constant_distribution</b>&lt; _RealType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::piecewise_constant_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a piecewise_constant_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A piecewise_constant_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RealType = double&gt; bool operator== (const piecewise_constant_distribution&lt; _RealType &gt; &amp; __d1, const piecewise_constant_distribution&lt; _RealType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two piecewise constant distributions have the same parameters.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::piecewise_constant_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a piecewise_constant_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A piecewise_constant_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
