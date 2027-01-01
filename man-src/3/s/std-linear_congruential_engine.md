---
title: "std::linear_congruential_engine(3)"
name: "std-linear_congruential_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-linear_congruential_engine/"
description: "std::linear_congruential_engine< _UIntType, __a, __c, __m > – A model of a linear congruential random number generator."
---

<p>std::linear_congruential_engine&lt; _UIntType, __a, __c, __m &gt; – A model of a linear congruential random number generator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _UIntType result_type</code></pre><h3>Public Member Functions</h3><p>linear_congruential_engine () Constructs a linear_congruential_engine random number generator engine with seed 1. template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; linear_congruential_engine (_Sseq &amp;__q) Constructs a linear_congruential_engine random number generator engine seeded from the seed sequence __q. linear_congruential_engine (result_type __s) Constructs a linear_congruential_engine random number generator engine with seed __s. The default seed value is 1. void discard (unsigned long long __z) Discard a sequence of random numbers. result_type operator() () Gets the next random number in the sequence. template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q) Reseeds the linear_congruential_engine random number generator engine sequence using values from the seed sequence __q. template&lt;typename _Sseq&gt; auto seed (_Sseq &amp;__q) -&gt; _If_seed_seq&lt; _Sseq &gt; void seed (result_type __s=default_seed) Reseeds the linear_congruential_engine random number generator engine sequence to the seed __s.</p><h3>Static Public Member Functions</h3><p>static constexpr result_type max () Gets the largest possible value in the output range. static constexpr result_type min () Gets the smallest possible value in the output range.</p><h3>Static Public Attributes</h3><p>static constexpr result_type default_seed static constexpr result_type increment static constexpr result_type modulus static constexpr result_type multiplier</p><h3>Friends</h3><p>template&lt;typename _UIntType1, _UIntType1 __a1, _UIntType1 __c1, _UIntType1 __m1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::linear_congruential_engine&lt; _UIntType1, __a1, __c1, __m1 &gt; &amp;__lcr) Writes the textual representation of the state x(i) of x to __os. bool operator== (const linear_congruential_engine &amp;__lhs, const linear_congruential_engine &amp;__rhs) Compares two linear congruential random number generator objects of the same type for equality. template&lt;typename _UIntType1, _UIntType1 __a1, _UIntType1 __c1, _UIntType1 __m1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::linear_congruential_engine&lt; _UIntType1, __a1, __c1, __m1 &gt; &amp;__lcr) Sets the state of the engine by reading its textual representation from __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt;</h3>
<p>class std::linear_congruential_engine&lt; _UIntType, __a, __c, __m &gt;&quot;A model of a linear congruential random number generator.</p>
<p>A random number generator that produces pseudorandom numbers via linear function: x_{i+1} ]</p>

<p>The template parameter _UIntType must be an unsigned integral type large enough to store values up to (__m-1). If the template parameter __m is 0, the modulus __m used is std::numeric_limits&lt;_UIntType&gt;::max() plus 1. Otherwise, the template parameters __a and __c must be less than __m.</p>

<p>The size of the state is $1$.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; typedef _UIntType <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::linear_congruential_engine () [inline]</h3>
<p>Constructs a linear_congruential_engine random number generator engine with seed 1.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::linear_congruential_engine (<b>result_type</b> __s) [inline], [explicit]</h3>
<p>Constructs a linear_congruential_engine random number generator engine with seed __s. The default seed value is 1.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The initial seed value.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::linear_congruential_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Constructs a linear_congruential_engine random number generator engine seeded from the seed sequence __q.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> the seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; void <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::discard (unsigned long long __z) [inline]</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; constexpr <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the largest possible value in the output range.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; constexpr <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the smallest possible value in the output range. The minimum depends on the __c parameter: if it is zero, the minimum generated must be &gt; 0, otherwise 0 is allowed.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::operator() () [inline]</h3>
<p>Gets the next random number in the sequence.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::seed (_Sseq &amp; __q)</h3>
<p>Reseeds the linear_congruential_engine random number generator engine sequence using values from the seed sequence __q.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> the seed sequence.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; template&lt;typename _Sseq&gt; auto <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::seed (_Sseq &amp; __q)-&gt;_If_seed_seq&lt; _Sseq &gt;</h3>
<p>Seeds the LCR engine with a value generated by __q.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; void <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::seed (<b>result_type</b> __s = default_seed)</h3>
<p>Reseeds the linear_congruential_engine random number generator engine sequence to the seed __s.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> The new seed.</p>
<p>Seeds the LCR with integral value __s, adjusted so that the ring identity is never a member of the convergence set.</p>
<p>Referenced by <b>std::linear_congruential_engine&lt; uint_fast32_t, 16807UL, 0UL, 2147483647UL &gt;::linear_congruential_engine()</b>, and <b>std::linear_congruential_engine&lt; uint_fast32_t, 16807UL, 0UL, 2147483647UL &gt;::linear_congruential_engine()</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; template&lt;typename _UIntType1, _UIntType1 __a1, _UIntType1 __c1, _UIntType1 __m1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::linear_congruential_engine</b>&lt; _UIntType1, __a1, __c1, __m1 &gt; &amp; __lcr) [friend]</h3>
<p>Writes the textual representation of the state x(i) of x to __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> The output stream.
<br/>
<i>__lcr</i> A % linear_congruential_engine random number generator.</p>
<p><b>Returns</b></p>
<p>__os.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; bool operator== (const <b>linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt; &amp; __lhs, const <b>linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt; &amp; __rhs) [friend]</h3>
<p>Compares two linear congruential random number generator objects of the same type for equality.</p>
<p><b>Parameters</b></p>
<p><i>__lhs</i> A linear congruential random number generator object.
<br/>
<i>__rhs</i> Another linear congruential random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; template&lt;typename _UIntType1, _UIntType1 __a1, _UIntType1 __c1, _UIntType1 __m1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::linear_congruential_engine</b>&lt; _UIntType1, __a1, __c1, __m1 &gt; &amp; __lcr) [friend]</h3>
<p>Sets the state of the engine by reading its textual representation from __is. The textual representation must have been previously written using an output stream whose imbued locale and whose type's template specialization arguments _CharT and _Traits were the same as those of __is.</p>

<p><b>Parameters</b></p>
<p><i>__is</i> The input stream.
<br/>
<i>__lcr</i> A % linear_congruential_engine random number generator.</p>
<p><b>Returns</b></p>
<p>__is.</p> <h2>Member Data Documentation</h2> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::increment [static], [constexpr]</h3>
<p>An increment.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::modulus [static], [constexpr]</h3>
<p>The modulus.</p> <h3>template&lt;typename _UIntType, _UIntType __a, _UIntType __c, _UIntType __m&gt; <b>result_type</b> <b>std::linear_congruential_engine</b>&lt; _UIntType, __a, __c, __m &gt;::multiplier [static], [constexpr]</h3>
<p>The multiplier.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
