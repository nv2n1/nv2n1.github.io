---
title: "std::independent_bits_engine(3)"
name: "std-independent_bits_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-independent_bits_engine/"
description: "std::independent_bits_engine< _RandomNumberEngine, __w, _UIntType >"
---

<p>std::independent_bits_engine&lt; _RandomNumberEngine, __w, _UIntType &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _UIntType result_type</code></pre><h3>Public Member Functions</h3><p>independent_bits_engine () Constructs a default independent_bits_engine engine. independent_bits_engine (_RandomNumberEngine &amp;&amp;__rng) Move constructs a independent_bits_engine engine. template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; independent_bits_engine (_Sseq &amp;__q) Generator construct a independent_bits_engine engine. independent_bits_engine (const _RandomNumberEngine &amp;__rng) Copy constructs a independent_bits_engine engine. independent_bits_engine (result_type __s) Seed constructs a independent_bits_engine engine. const _RandomNumberEngine &amp; base () const noexcept Gets a const reference to the underlying generator engine object. void discard (unsigned long long __z) Discard a sequence of random numbers. result_type operator() () Gets the next value in the generated random number sequence. void seed () Reseeds the independent_bits_engine object with the default seed for the underlying base class generator engine. template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q) Reseeds the independent_bits_engine object with the given seed sequence. void seed (result_type __s) Reseeds the independent_bits_engine object with the default seed for the underlying base class generator engine.</p><h3>Static Public Member Functions</h3><p>static constexpr result_type max () Gets the maximum value in the generated random number range. static constexpr result_type min () Gets the minimum value in the generated random number range.</p><h3>Friends</h3><p>bool operator== (const independent_bits_engine &amp;__lhs, const independent_bits_engine &amp;__rhs) Compares two independent_bits_engine random number generator objects of the same type for equality. template&lt;typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::independent_bits_engine&lt; _RandomNumberEngine, __w, _UIntType &gt; &amp;__x) Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt;</h3>
<p>class std::independent_bits_engine&lt; _RandomNumberEngine, __w, _UIntType &gt;&quot;Produces random numbers by combining random numbers from some base engine to produce random numbers with a specified number of bits __w.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; typedef _UIntType <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::independent_bits_engine () [inline]</h3>
<p>Constructs a default independent_bits_engine engine. The underlying engine is default constructed as well.</p>
<p>Referenced by <b>operator==</b>.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::independent_bits_engine (const _RandomNumberEngine &amp; __rng) [inline], [explicit]</h3>
<p>Copy constructs a independent_bits_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::independent_bits_engine (_RandomNumberEngine &amp;&amp; __rng) [inline], [explicit]</h3>
<p>Move constructs a independent_bits_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p>
<p>References <b>std::move()</b>.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::independent_bits_engine (<b>result_type</b> __s) [inline], [explicit]</h3>
<p>Seed constructs a independent_bits_engine engine. Constructs the underlying generator engine seeded with __s.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A seed value for the base class engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::independent_bits_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Generator construct a independent_bits_engine engine.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; const _RandomNumberEngine &amp; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::base () const [inline], [noexcept]</h3>
<p>Gets a const reference to the underlying generator engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; void <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::discard (unsigned long long __z) [inline]</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; constexpr <b>result_type</b> <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the maximum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; constexpr <b>result_type</b> <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the minimum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; <b>independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;<b>::result_type</b> <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::operator() ()</h3>
<p>Gets the next value in the generated random number sequence.</p>
<p>References <b>std::__lg()</b>, <b>std::__numeric_limits_base::digits</b>, and <b>std::numeric_limits&lt; _Tp &gt;::max()</b>.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; void <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::seed () [inline]</h3>
<p>Reseeds the independent_bits_engine object with the default seed for the underlying base class generator engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::seed (_Sseq &amp; __q) [inline]</h3>
<p>Reseeds the independent_bits_engine object with the given seed sequence.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed generator function.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; void <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt;::seed (<b>result_type</b> __s) [inline]</h3>
<p>Reseeds the independent_bits_engine object with the default seed for the underlying base class generator engine.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; bool operator== (const <b>independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt; &amp; __lhs, const <b>independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt; &amp; __rhs) [friend]</h3>
<p>Compares two independent_bits_engine random number generator objects of the same type for equality.</p>
<p><b>Parameters</b></p>
<p><i>__lhs</i> A independent_bits_engine random number generator object.
<br/>
<i>__rhs</i> Another independent_bits_engine random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p>
<p>References <b>independent_bits_engine()</b>.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __w, typename _UIntType&gt; template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::independent_bits_engine</b>&lt; _RandomNumberEngine, __w, _UIntType &gt; &amp; __x) [friend]</h3>
<p>Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A independent_bits_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with the state of __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
