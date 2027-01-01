---
title: "std::mersenne_twister_engine(3)"
name: "std-mersenne_twister_engine"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-mersenne_twister_engine/"
description: "std::mersenne_twister_engine< _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f >"
---

<p>std::mersenne_twister_engine&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef _UIntType result_type</code></pre><h3>Public Member Functions</h3><pre><code>template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; mersenne_twister_engine (_Sseq &amp;__q)
Constructs a mersenne_twister_engine random number generator engine seeded from the seed sequence __q. mersenne_twister_engine (result_type __sd)
void discard (unsigned long long __z)
Discard a sequence of random numbers. result_type operator() ()
template&lt;typename _Sseq&gt; _If_seed_seq&lt; _Sseq &gt; seed (_Sseq &amp;__q)
template&lt;typename _Sseq&gt; auto seed (_Sseq &amp;__q) -&gt; _If_seed_seq&lt; _Sseq &gt;
void seed (result_type __sd=default_seed)</code></pre><h3>Static Public Member Functions</h3><p>static constexpr result_type max () Gets the largest possible value in the output range. static constexpr result_type min () Gets the smallest possible value in the output range.</p><h3>Static Public Attributes</h3><p>static constexpr result_type default_seed static constexpr result_type initialization_multiplier static constexpr size_t mask_bits static constexpr size_t shift_size static constexpr size_t state_size static constexpr result_type tempering_b static constexpr result_type tempering_c static constexpr result_type tempering_d static constexpr size_t tempering_l static constexpr size_t tempering_s static constexpr size_t tempering_t static constexpr size_t tempering_u static constexpr size_t word_size static constexpr result_type xor_mask</p><h3>Friends</h3><p>template&lt;typename _UIntType1, size_t __w1, size_t __n1, size_t __m1, size_t __r1, _UIntType1 __a1, size_t __u1, _UIntType1 __d1, size_t __s1, _UIntType1 __b1, size_t __t1, _UIntType1 __c1, size_t __l1, _UIntType1 __f1, typename _CharT, typename _Traits&gt; std::basic_ostream&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (std::basic_ostream&lt; _CharT, _Traits &gt; &amp;__os, const std::mersenne_twister_engine&lt; _UIntType1, __w1, __n1, __m1, __r1, __a1, __u1, __d1, __s1, __b1, __t1, __c1, __l1, __f1 &gt; &amp;__x) Inserts the current state of a % mersenne_twister_engine random number generator engine __x into the output stream __os. bool operator== (const mersenne_twister_engine &amp;__lhs, const mersenne_twister_engine &amp;__rhs) Compares two % mersenne_twister_engine random number generator objects of the same type for equality. template&lt;typename _UIntType1, size_t __w1, size_t __n1, size_t __m1, size_t __r1, _UIntType1 __a1, size_t __u1, _UIntType1 __d1, size_t __s1, _UIntType1 __b1, size_t __t1, _UIntType1 __c1, size_t __l1, _UIntType1 __f1, typename _CharT, typename _Traits&gt; std::basic_istream&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (std::basic_istream&lt; _CharT, _Traits &gt; &amp;__is, std::mersenne_twister_engine&lt; _UIntType1, __w1, __n1, __m1, __r1, __a1, __u1, __d1, __s1, __b1, __t1, __c1, __l1, __f1 &gt; &amp;__x) Extracts the current state of a % mersenne_twister_engine random number generator engine __x from the input stream __is.</p><h2>Detailed Description</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt;</h3>
<p>class std::mersenne_twister_engine&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;&quot;A generalized feedback shift register discrete random number generator.</p>

<p>This algorithm avoids multiplication and division and is designed to be friendly to a pipelined architecture. If the parameters are chosen correctly, this generator will produce numbers with a very long period and fairly good apparent entropy, although still not cryptographically strong.</p>

<p>The best way to use this generator is with the predefined mt19937 class.</p>

<p>This algorithm was originally invented by Makoto Matsumoto and Takuji Nishimura.</p>

<p><b>Template Parameters</b></p>
<p><i>__w</i> Word size, the number of bits in each element of the state vector.
<br/>
<i>__n</i> The degree of recursion.
<br/>
<i>__m</i> The period parameter.
<br/>
<i>__r</i> The separation point bit index.
<br/>
<i>__a</i> The last row of the twist matrix.
<br/>
<i>__u</i> The first right-shift tempering matrix parameter.
<br/>
<i>__d</i> The first right-shift tempering matrix mask.
<br/>
<i>__s</i> The first left-shift tempering matrix parameter.
<br/>
<i>__b</i> The first left-shift tempering matrix mask.
<br/>
<i>__t</i> The second left-shift tempering matrix parameter.
<br/>
<i>__c</i> The second left-shift tempering matrix mask.
<br/>
<i>__l</i> The second right-shift tempering matrix parameter.
<br/>
<i>__f</i> Initialization multiplier.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; typedef _UIntType <b>std::mersenne_twister_engine</b>&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;::result_type</h3>
<p>The type of the generated random value.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; template&lt;typename _Sseq, typename = _If_seed_seq&lt;_Sseq&gt;&gt; <b>std::mersenne_twister_engine</b>&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;::mersenne_twister_engine (_Sseq &amp; __q) [inline], [explicit]</h3>
<p>Constructs a mersenne_twister_engine random number generator engine seeded from the seed sequence __q.</p>
<p><b>Parameters</b></p>
<p><i>__q</i> the seed sequence.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; void <b>std::mersenne_twister_engine</b>&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;::discard (unsigned long long __z)</h3>
<p>Discard a sequence of random numbers.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; constexpr <b>result_type</b> <b>std::mersenne_twister_engine</b>&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;::max () [inline], [static], [constexpr]</h3>
<p>Gets the largest possible value in the output range.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; constexpr <b>result_type</b> <b>std::mersenne_twister_engine</b>&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt;::min () [inline], [static], [constexpr]</h3>
<p>Gets the smallest possible value in the output range.</p> <h2>Friends And Related Symbol Documentation</h2> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; template&lt;typename _UIntType1, size_t __w1, size_t __n1, size_t __m1, size_t __r1, _UIntType1 __a1, size_t __u1, _UIntType1 __d1, size_t __s1, _UIntType1 __b1, size_t __t1, _UIntType1 __c1, size_t __l1, _UIntType1 __f1, typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; operator&lt;&lt; (<b>std::basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os, const <b>std::mersenne_twister_engine</b>&lt; _UIntType1, __w1, __n1, __m1, __r1, __a1, __u1, __d1, __s1, __b1, __t1, __c1, __l1, __f1 &gt; &amp; __x) [friend]</h3>
<p>Inserts the current state of a % mersenne_twister_engine random number generator engine __x into the output stream __os.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> An output stream.
<br/>
<i>__x</i> A % mersenne_twister_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The output stream with the state of __x inserted or in an error state.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; bool operator== (const mersenne_twister_engine&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt; &amp; __lhs, const mersenne_twister_engine&lt; _UIntType, __w, __n, __m, __r, __a, __u, __d, __s, __b, __t, __c, __l, __f &gt; &amp; __rhs) [friend]</h3>
<p>Compares two % mersenne_twister_engine random number generator objects of the same type for equality.</p>
<p><b>Parameters</b></p>
<p><i>__lhs</i> A % mersenne_twister_engine random number generator object.
<br/>
<i>__rhs</i> Another % mersenne_twister_engine random number generator object.</p>
<p><b>Returns</b></p>
<p>true if the infinite sequences of generated values would be equal, false otherwise.</p> <h3>template&lt;typename _UIntType, size_t __w, size_t __n, size_t __m, size_t __r, _UIntType __a, size_t __u, _UIntType __d, size_t __s, _UIntType __b, size_t __t, _UIntType __c, size_t __l, _UIntType __f&gt; template&lt;typename _UIntType1, size_t __w1, size_t __n1, size_t __m1, size_t __r1, _UIntType1 __a1, size_t __u1, _UIntType1 __d1, size_t __s1, _UIntType1 __b1, size_t __t1, _UIntType1 __c1, size_t __l1, _UIntType1 __f1, typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; operator&gt;&gt; (<b>std::basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, <b>std::mersenne_twister_engine</b>&lt; _UIntType1, __w1, __n1, __m1, __r1, __a1, __u1, __d1, __s1, __b1, __t1, __c1, __l1, __f1 &gt; &amp; __x) [friend]</h3>
<p>Extracts the current state of a % mersenne_twister_engine random number generator engine __x from the input stream __is.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> An input stream.
<br/>
<i>__x</i> A % mersenne_twister_engine random number generator engine.</p>
<p><b>Returns</b></p>
<p>The input stream with the state of __x extracted or in an error state.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
