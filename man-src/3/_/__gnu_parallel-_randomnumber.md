---
title: "__gnu_parallel::_RandomNumber(3)"
name: "__gnu_parallel-_randomnumber"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_parallel-_randomnumber/"
description: "__gnu_parallel::_RandomNumber – Random number generator, based on the Mersenne twister."
---

<p>__gnu_parallel::_RandomNumber – Random number generator, based on the Mersenne twister.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;random_number.h&gt;</code></pre><h3>Public Member Functions</h3><p>_RandomNumber () Default constructor. Seed with 0. _RandomNumber (uint32_t __seed, uint64_t _M_supremum=0x100000000ULL) Constructor. unsigned long __genrand_bits (int __bits) Generate a number of random bits, run-time parameter. uint32_t operator() () Generate unsigned random 32-bit integer. uint32_t operator() (uint64_t local_supremum) Generate unsigned random 32-bit integer in the interval [0,local_supremum).</p><h2>Detailed Description</h2>
<p>Random number generator, based on the Mersenne twister.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_parallel::_RandomNumber::_RandomNumber () [inline]</h3>
<p>Default constructor. Seed with 0.</p> <h3>__gnu_parallel::_RandomNumber::_RandomNumber (uint32_t __seed, uint64_t _M_supremum = 0x100000000ULL) [inline]</h3>
<p>Constructor.</p>
<p><b>Parameters</b></p>
<p><i>__seed</i> Random __seed.
<br/>
<i>_M_supremum</i> Generate integer random numbers in the interval [0,_M_supremum).</p> <h2>Member Function Documentation</h2> <h3>unsigned long __gnu_parallel::_RandomNumber::__genrand_bits (int __bits) [inline]</h3>
<p>Generate a number of random bits, run-time parameter.</p>
<p><b>Parameters</b></p>
<p><i>__bits</i> Number of bits to generate.</p> <h3>uint32_t __gnu_parallel::_RandomNumber::operator() () [inline]</h3>
<p>Generate unsigned random 32-bit integer.</p> <h3>uint32_t __gnu_parallel::_RandomNumber::operator() (uint64_t local_supremum) [inline]</h3>
<p>Generate unsigned random 32-bit integer in the interval [0,local_supremum).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
