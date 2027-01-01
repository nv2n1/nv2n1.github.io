---
title: "std::fisher_f_distribution(3)"
name: "std-fisher_f_distribution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-fisher_f_distribution/"
description: "std::fisher_f_distribution< _RealType > – A fisher_f_distribution random number distribution."
---

<p>std::fisher_f_distribution&lt; _RealType &gt; – A fisher_f_distribution random number distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Classes</h3><p>struct param_type</p><h3>Public Types</h3><pre><code>typedef _RealType result_type</code></pre><h3>Public Member Functions</h3><p>fisher_f_distribution (_RealType __m, _RealType __n=_RealType(1)) fisher_f_distribution (const param_type &amp;__p) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _ForwardIterator, typename _UniformRandomNumberGenerator&gt; void __generate (_ForwardIterator __f, _ForwardIterator __t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng) template&lt;typename _UniformRandomNumberGenerator&gt; void __generate (result_type *__f, result_type *__t, _UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) _RealType m () const result_type max () const Returns the least upper bound value of the distribution. result_type min () const Returns the greatest lower bound value of the distribution. _RealType n () const template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng) Generating functions. template&lt;typename _UniformRandomNumberGenerator&gt; result_type operator() (_UniformRandomNumberGenerator &amp;__urng, const param_type &amp;__p) param_type param () const Returns the parameter set of the distribution. void param (const param_type &amp;__param) Sets the parameter set of the distribution. void reset () Resets the distribution state.</p><h3>Friends</h3><p>template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::fisher_f_distribution&lt; _RealType1 &gt; &amp;__x) Inserts a fisher_f_distribution random number distribution __x into the output stream __os. bool operator== (const fisher_f_distribution &amp;__d1, const fisher_f_distribution &amp;__d2) Return true if two Fisher f distributions have the same parameters and the sequences that would be generated are equal. template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::fisher_f_distribution&lt; _RealType1 &gt; &amp;__x) Extracts a fisher_f_distribution random number distribution __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RealType = double&gt;</h3>
<p>class std::fisher_f_distribution&lt; _RealType &gt;&quot;A fisher_f_distribution random number distribution.</p>
<p>The formula for the normal probability mass function is p(x|m,n) = ac{Gamma((m+n)/2)}{Gamma(m/2)Gamma(n/2)} <br/> (ac{m}{n})^{m/2} x^{(m/2)-1} <br/> (1 + ac{mx}{n})^{-(m+n)/2} ]</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RealType = double&gt; typedef _RealType <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::result_type</h3>
<p>The type of the range of the distribution.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::max () const [inline]</h3>
<p>Returns the least upper bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; <b>result_type</b> <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::min () const [inline]</h3>
<p>Returns the greatest lower bound value of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _UniformRandomNumberGenerator&gt; <b>result_type</b> <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::operator() (_UniformRandomNumberGenerator &amp; __urng) [inline]</h3>
<p>Generating functions.</p> <h3>template&lt;typename _RealType = double&gt; <b>param_type</b> <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::param () const [inline]</h3>
<p>Returns the parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::param (const <b>param_type</b> &amp; __param) [inline]</h3>
<p>Sets the parameter set of the distribution.</p>
<p><b>Parameters</b></p>
<p><i>__param</i> The new parameter set of the distribution.</p> <h3>template&lt;typename _RealType = double&gt; void <b>std::fisher_f_distribution</b>&lt; _RealType &gt;::reset () [inline]</h3>
<p>Resets the distribution state.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::fisher_f_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Inserts a fisher_f_distribution random number distribution __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A fisher_f_distribution random number distribution.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RealType = double&gt; bool operator== (const fisher_f_distribution&lt; _RealType &gt; &amp; __d1, const fisher_f_distribution&lt; _RealType &gt; &amp; __d2) [friend]</h3>
<p>Return true if two Fisher f distributions have the same parameters and the sequences that would be generated are equal.</p> <h3>template&lt;typename _RealType = double&gt; template&lt;typename _RealType1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::fisher_f_distribution</b>&lt; _RealType1 &gt; &amp; __x) [friend]</h3>
<p>Extracts a fisher_f_distribution random number distribution __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A fisher_f_distribution random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
