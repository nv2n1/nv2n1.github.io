---
title: "std::shuffle_order_engine(3)"
name: "std-shuffle_order_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-shuffle_order_engine/"
description: "std::shuffle_order_engine< _RandomNumberEngine, __k > – Produces random numbers by reordering random numbers from some base engine."
---

<p>std::shuffle_order_engine&lt; _RandomNumberEngine, __k &gt; – Produces random numbers by reordering random numbers from some base engine.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>template&lt;typename _Sseq&gt; using _If_seed_seq
typedef _RandomNumberEngine::result_type result_type</code></pre><h3>Public Member Functions</h3><p>shuffle_order_engine () Constructs a default shuffle_order_engine engine. shuffle_order_engine (_RandomNumberEngine &amp;&amp;__rng) Move constructs a shuffle_order_engine engine. template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; shuffle_order_engine (_Sseq &amp;__q) Generator construct a shuffle_order_engine engine. shuffle_order_engine (const _RandomNumberEngine &amp;__rng) Copy constructs a shuffle_order_engine engine. shuffle_order_engine (result_type __s) Seed constructs a shuffle_order_engine engine. const _RandomNumberEngine &amp; base () const noexcept void discard (unsigned long long __z) result_type operator() () void seed () Reseeds the shuffle_order_engine object with the default seed for the underlying base class generator engine. template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q) Reseeds the shuffle_order_engine object with the given seed sequence. void seed (result_type __s) Reseeds the shuffle_order_engine object with the default seed for the underlying base class generator engine.</p><h3>Static Public Member Functions</h3><pre><code>static constexpr result_type max ()
static constexpr result_type min ()</code></pre><h3>Static Public Attributes</h3><p>static constexpr size_t table_size</p><h3>Friends</h3><p>template&lt;typename _RandomNumberEngine1, size_t __k1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::shuffle_order_engine&lt; _RandomNumberEngine1, __k1 &gt; &amp;__x) Inserts the current state of a shuffle_order_engine random number generator engine __x into the output stream __os. bool operator== (const shuffle_order_engine &amp;__lhs, const shuffle_order_engine &amp;__rhs) template&lt;typename _RandomNumberEngine1, size_t __k1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::shuffle_order_engine&lt; _RandomNumberEngine1, __k1 &gt; &amp;__x) Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt;</h3>
<p>class std::shuffle_order_engine&lt; _RandomNumberEngine, __k &gt;&quot;Produces random numbers by reordering random numbers from some base engine.</p>
<p>The values from the base engine are stored in a sequence of size __k and shuffled by an algorithm that depends on those values.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; typedef _RandomNumberEngine::result_type <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::shuffle_order_engine () [inline]</h3>
<p>Constructs a default shuffle_order_engine engine. The underlying engine is default constructed as well.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::shuffle_order_engine (const _RandomNumberEngine &amp; __rng) [inline], [explicit]</h3>
<p>Copy constructs a shuffle_order_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::shuffle_order_engine (_RandomNumberEngine &amp;&amp; __rng) [inline], [explicit]</h3>
<p>Move constructs a shuffle_order_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::shuffle_order_engine (<b>result_type</b> __s) [inline], [explicit]</h3>
<p>Seed constructs a shuffle_order_engine engine. Constructs the underlying generator engine seeded with __s.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A seed value for the base class engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::shuffle_order_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Generator construct a shuffle_order_engine engine.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; const _RandomNumberEngine &amp; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::base () const [inline], [noexcept]</h3>
<p>Gets a const reference to the underlying generator engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; void <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::discard (unsigned long long __z) [inline]</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; constexpr <b>result_type</b> <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the maximum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; constexpr <b>result_type</b> <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the minimum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; <b>shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;<b>::result_type</b> <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::operator() ()</h3>
<p>Gets the next value in the generated random number sequence.</p>
<p>References <b>std::max()</b>, and <b>std::min()</b>.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; void <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::seed () [inline]</h3>
<p>Reseeds the shuffle_order_engine object with the default seed for the underlying base class generator engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::seed (_Sseq &amp; __q) [inline]</h3>
<p>Reseeds the shuffle_order_engine object with the given seed sequence.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed generator function.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; void <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt;::seed (<b>result_type</b> __s) [inline]</h3>
<p>Reseeds the shuffle_order_engine object with the default seed for the underlying base class generator engine.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; template&lt;typename _RandomNumberEngine1, size_t __k1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine1, __k1 &gt; &amp; __x) [friend]</h3>
<p>Inserts the current state of a shuffle_order_engine random number generator engine __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A shuffle_order_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; bool operator== (const <b>shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt; &amp; __lhs, const <b>shuffle_order_engine</b>&lt; _RandomNumberEngine, __k &gt; &amp; __rhs) [friend]</h3>
<p>Compares two shuffle_order_engine random number generator objects of the same type for equality.</p>

<p><b>Parameters</b></p>
<p><i>__lhs</i> A shuffle_order_engine random number generator object.
<br/>
<i>__rhs</i> Another shuffle_order_engine random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __k&gt; template&lt;typename _RandomNumberEngine1, size_t __k1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::shuffle_order_engine</b>&lt; _RandomNumberEngine1, __k1 &gt; &amp; __x) [friend]</h3>
<p>Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A shuffle_order_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with the state of __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
