---
title: "std::subtract_with_carry_engine(3)"
name: "std-subtract_with_carry_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-subtract_with_carry_engine/"
description: "std::subtract_with_carry_engine< _UIntType, __w, __s, __r > – The Marsaglia-Zaman generator."
---

<p>std::subtract_with_carry_engine&lt; _UIntType, __w, __s, __r &gt; – The Marsaglia-Zaman generator.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _UIntType result_type</code></pre><h3>Public Member Functions</h3><p>template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; subtract_with_carry_engine (_Sseq &amp;__q) Constructs a subtract_with_carry_engine random number engine seeded from the seed sequence __q. subtract_with_carry_engine (result_type __sd) Constructs an explicitly seeded subtract_with_carry_engine random number generator. void discard (unsigned long long __z) Discard a sequence of random numbers. result_type operator() () Gets the next random number in the sequence. template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q) Seeds the initial state $x_0$ of the % subtract_with_carry_engine random number generator. template&lt;typename _Sseq&gt; auto seed (_Sseq &amp;__q) -&gt; _If_seed_seq&lt; _Sseq &gt; void seed (result_type __sd=default_seed) Seeds the initial state $x_0$ of the random number generator.</p><h3>Static Public Member Functions</h3><p>static constexpr result_type max () Gets the inclusive maximum value of the range of random integers returned by this generator. static constexpr result_type min () Gets the inclusive minimum value of the range of random integers returned by this generator.</p><h3>Static Public Attributes</h3><p>static constexpr result_type default_seed static constexpr size_t long_lag static constexpr size_t short_lag static constexpr size_t word_size</p><h3>Friends</h3><p>template&lt;typename _UIntType1, size_t __w1, size_t __s1, size_t __r1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::subtract_with_carry_engine&lt; _UIntType1, __w1, __s1, __r1 &gt; &amp;__x) Inserts the current state of a % subtract_with_carry_engine random number generator engine __x into the output stream __os. bool operator== (const subtract_with_carry_engine &amp;__lhs, const subtract_with_carry_engine &amp;__rhs) Compares two % subtract_with_carry_engine random number generator objects of the same type for equality. template&lt;typename _UIntType1, size_t __w1, size_t __s1, size_t __r1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::subtract_with_carry_engine&lt; _UIntType1, __w1, __s1, __r1 &gt; &amp;__x) Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt;</h3>
<p>class std::subtract_with_carry_engine&lt; _UIntType, __w, __s, __r &gt;&quot;The Marsaglia-Zaman generator.</p>
<p>This is a model of a Generalized Fibonacci discrete random number generator, sometimes referred to as the SWC generator.</p>

<p>A discrete random number generator that produces pseudorandom numbers using: x_{i} ]</p>

<p>The size of the state is $r$ and the maximum period of the generator is $(m^r - m^s - 1)$.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; typedef _UIntType <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::subtract_with_carry_engine (<b>result_type</b> __sd) [inline], [explicit]</h3>
<p>Constructs an explicitly seeded subtract_with_carry_engine random number generator.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::subtract_with_carry_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Constructs a subtract_with_carry_engine random number engine seeded from the seed sequence __q.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> the seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; void <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::discard (unsigned long long __z) [inline]</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; constexpr <b>result_type</b> <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the inclusive maximum value of the range of random integers returned by this generator.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; constexpr <b>result_type</b> <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the inclusive minimum value of the range of random integers returned by this generator.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; subtract_with_carry_engine&lt; _UIntType, __w, __s, __r &gt;<b>::result_type</b> <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::operator() ()</h3>
<p>Gets the next random number in the sequence.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::seed (_Sseq &amp; __q)</h3>
<p>Seeds the initial state $x_0$ of the % subtract_with_carry_engine random number generator.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; void <b>std::subtract_with_carry_engine</b>&lt; _UIntType, __w, __s, __r &gt;::seed (<b>result_type</b> __sd = default_seed)</h3>
<p>Seeds the initial state $x_0$ of the random number generator. N1688[4.19] modifies this as follows. If __value == 0, sets value to 19780503. In any case, with a linear congruential generator lcg(i) having parameters $ m_{lcg} = 2147483563, a_{lcg} = 40014, c_{lcg} = 0, and lcg(0) = value $, sets $ x_{-r} ots x_{-1} $ to $ lcg(1) ots lcg(r) $ respectively. If $ x_{-1} = 0 $ set carry to 1, otherwise sets carry to 0.</p>
<p>Referenced by <b>std::subtract_with_carry_engine&lt; uint_fast32_t, 24, 10, 24 &gt;::subtract_with_carry_engine()</b>, and <b>std::subtract_with_carry_engine&lt; uint_fast32_t, 24, 10, 24 &gt;::subtract_with_carry_engine()</b>.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; template&lt;typename _UIntType1, size_t __w1, size_t __s1, size_t __r1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::subtract_with_carry_engine</b>&lt; _UIntType1, __w1, __s1, __r1 &gt; &amp; __x) [friend]</h3>
<p>Inserts the current state of a % subtract_with_carry_engine random number generator engine __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A % subtract_with_carry_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; bool operator== (const subtract_with_carry_engine&lt; _UIntType, __w, __s, __r &gt; &amp; __lhs, const subtract_with_carry_engine&lt; _UIntType, __w, __s, __r &gt; &amp; __rhs) [friend]</h3>
<p>Compares two % subtract_with_carry_engine random number generator objects of the same type for equality.</p>
<p><b>Parameters</b></p>
<p><i>__lhs</i> A % subtract_with_carry_engine random number generator object.
<br/>
<i>__rhs</i> Another % subtract_with_carry_engine random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __s, size_t __r&gt; template&lt;typename _UIntType1, size_t __w1, size_t __s1, size_t __r1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::subtract_with_carry_engine</b>&lt; _UIntType1, __w1, __s1, __r1 &gt; &amp; __x) [friend]</h3>
<p>Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A % subtract_with_carry_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with the state of __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
