---
title: "std::discard_block_engine(3)"
name: "std-discard_block_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-discard_block_engine/"
description: "std::discard_block_engine< _RandomNumberEngine, __p, __r >"
---

<p>std::discard_block_engine&lt; _RandomNumberEngine, __p, __r &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>template&lt;typename _Sseq&gt; using _If_seed_seq
typedef _RandomNumberEngine::result_type result_type</code></pre><h3>Public Member Functions</h3><p>discard_block_engine () Constructs a default discard_block_engine engine. discard_block_engine (_RandomNumberEngine &amp;&amp;__rng) Move constructs a discard_block_engine engine. template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; discard_block_engine (_Sseq &amp;__q) Generator construct a discard_block_engine engine. discard_block_engine (const _RandomNumberEngine &amp;__rng) Copy constructs a discard_block_engine engine. discard_block_engine (result_type __s) Seed constructs a discard_block_engine engine. const _RandomNumberEngine &amp; base () const noexcept Gets a const reference to the underlying generator engine object. void discard (unsigned long long __z) Discard a sequence of random numbers. result_type operator() () Gets the next value in the generated random number sequence. void seed () Reseeds the discard_block_engine object with the default seed for the underlying base class generator engine. template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q) Reseeds the discard_block_engine object with the given seed sequence. void seed (result_type __s) Reseeds the discard_block_engine object with the default seed for the underlying base class generator engine.</p><h3>Static Public Member Functions</h3><p>static constexpr result_type max () Gets the maximum value in the generated random number range. static constexpr result_type min () Gets the minimum value in the generated random number range.</p><h3>Static Public Attributes</h3><p>static constexpr size_t block_size static constexpr size_t used_block</p><h3>Friends</h3><p>template&lt;typename _RandomNumberEngine1, size_t __p1, size_t __r1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::discard_block_engine&lt; _RandomNumberEngine1, __p1, __r1 &gt; &amp;__x) Inserts the current state of a discard_block_engine random number generator engine __x into the output stream __os. bool operator== (const discard_block_engine &amp;__lhs, const discard_block_engine &amp;__rhs) Compares two discard_block_engine random number generator objects of the same type for equality. template&lt;typename _RandomNumberEngine1, size_t __p1, size_t __r1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::discard_block_engine&lt; _RandomNumberEngine1, __p1, __r1 &gt; &amp;__x) Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt;</h3>
<p>class std::discard_block_engine&lt; _RandomNumberEngine, __p, __r &gt;&quot;Produces random numbers from some base engine by discarding blocks of data.</p>

<p>0 &lt;= __r &lt;= __p</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; typedef _RandomNumberEngine::result_type <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard_block_engine () [inline]</h3>
<p>Constructs a default discard_block_engine engine. The underlying engine is default constructed as well.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard_block_engine (const _RandomNumberEngine &amp; __rng) [inline], [explicit]</h3>
<p>Copy constructs a discard_block_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard_block_engine (_RandomNumberEngine &amp;&amp; __rng) [inline], [explicit]</h3>
<p>Move constructs a discard_block_engine engine. Copies an existing base class random number generator.</p>
<p><b>Parameters</b></p>
<p><i>__rng</i> An existing (base class) engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard_block_engine (<b>result_type</b> __s) [inline], [explicit]</h3>
<p>Seed constructs a discard_block_engine engine. Constructs the underlying generator engine seeded with __s.</p>
<p><b>Parameters</b></p>
<p><i>__s</i> A seed value for the base class engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard_block_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Generator construct a discard_block_engine engine.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; const _RandomNumberEngine &amp; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::base () const [inline], [noexcept]</h3>
<p>Gets a const reference to the underlying generator engine object.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; void <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::discard (unsigned long long __z) [inline]</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; constexpr <b>result_type</b> <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the maximum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; constexpr <b>result_type</b> <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the minimum value in the generated random number range.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; <b>discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;<b>::result_type</b> <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::operator() ()</h3>
<p>Gets the next value in the generated random number sequence.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; void <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::seed () [inline]</h3>
<p>Reseeds the discard_block_engine object with the default seed for the underlying base class generator engine.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::seed (_Sseq &amp; __q) [inline]</h3>
<p>Reseeds the discard_block_engine object with the given seed sequence.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> A seed generator function.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; void <b>std::discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt;::seed (<b>result_type</b> __s) [inline]</h3>
<p>Reseeds the discard_block_engine object with the default seed for the underlying base class generator engine.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; template&lt;typename _RandomNumberEngine1, size_t __p1, size_t __r1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::discard_block_engine</b>&lt; _RandomNumberEngine1, __p1, __r1 &gt; &amp; __x) [friend]</h3>
<p>Inserts the current state of a discard_block_engine random number generator engine __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A discard_block_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; bool operator== (const <b>discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt; &amp; __lhs, const <b>discard_block_engine</b>&lt; _RandomNumberEngine, __p, __r &gt; &amp; __rhs) [friend]</h3>
<p>Compares two discard_block_engine random number generator objects of the same type for equality.</p>
<p><b>Parameters</b></p>
<p><i>__lhs</i> A discard_block_engine random number generator object.
<br/>
<i>__rhs</i> Another discard_block_engine random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p> <h3>template&lt;typename _RandomNumberEngine, size_t __p, size_t __r&gt; template&lt;typename _RandomNumberEngine1, size_t __p1, size_t __r1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::discard_block_engine</b>&lt; _RandomNumberEngine1, __p1, __r1 &gt; &amp; __x) [friend]</h3>
<p>Extracts the current state of a % subtract_with_carry_engine random number generator engine __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A discard_block_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with the state of __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
