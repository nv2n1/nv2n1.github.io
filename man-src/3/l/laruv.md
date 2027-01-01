---
title: "laruv(3)"
name: "laruv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laruv/"
description: "laruv – laruv: random uniform vector"
---

<p>laruv – laruv: random uniform vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaruv (iseed, n, x) DLARUV returns a vector of n random real numbers from a uniform distribution. subroutine slaruv (iseed, n, x) SLARUV returns a vector of n random real numbers from a uniform distribution.</p> <h2>Function Documentation</h2> <h3>subroutine dlaruv (integer, dimension( 4 ) iseed, integer n, double precision, dimension( n ) x)</h3>
<p><b>DLARUV</b> returns a vector of n random real numbers from a uniform distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARUV returns a vector of n random real numbers from a uniform (0,1)
!&gt; distribution (n &lt;= 128).
!&gt;
!&gt; This is an auxiliary routine called by DLARNV and ZLARNV.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISEED</i></p>
<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated. N &lt;= 128.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (N)
!&gt;          The generated random numbers.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine uses a multiplicative congruential method with modulus
!&gt;  2**48 and multiplier 33952834046453 (see G.S.Fishman,
!&gt;  'Multiplicative congruential random number generators with modulus
!&gt;  2**b: an exhaustive analysis for b = 32 and a partial analysis for
!&gt;  b = 48', Math. Comp. 189, pp 331-344, 1990).
!&gt;
!&gt;  48-bit integers are stored in 4 integer array elements with 12 bits
!&gt;  per element. Hence the routine is portable across machines with
!&gt;  integers of 32 bits or more.
!&gt; </pre> <h3>subroutine slaruv (integer, dimension( 4 ) iseed, integer n, real, dimension( n ) x)</h3>
<p><b>SLARUV</b> returns a vector of n random real numbers from a uniform distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARUV returns a vector of n random real numbers from a uniform (0,1)
!&gt; distribution (n &lt;= 128).
!&gt;
!&gt; This is an auxiliary routine called by SLARNV and CLARNV.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISEED</i></p>
<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated. N &lt;= 128.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (N)
!&gt;          The generated random numbers.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine uses a multiplicative congruential method with modulus
!&gt;  2**48 and multiplier 33952834046453 (see G.S.Fishman,
!&gt;  'Multiplicative congruential random number generators with modulus
!&gt;  2**b: an exhaustive analysis for b = 32 and a partial analysis for
!&gt;  b = 48', Math. Comp. 189, pp 331-344, 1990).
!&gt;
!&gt;  48-bit integers are stored in 4 integer array elements with 12 bits
!&gt;  per element. Hence the routine is portable across machines with
!&gt;  integers of 32 bits or more.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
