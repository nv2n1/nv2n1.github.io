---
title: "larnv(3)"
name: "larnv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larnv/"
description: "larnv – larnv: random vector"
---

<p>larnv – larnv: random vector</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarnv (idist, iseed, n, x) CLARNV returns a vector of random numbers from a uniform or normal distribution. subroutine dlarnv (idist, iseed, n, x) DLARNV returns a vector of random numbers from a uniform or normal distribution. subroutine slarnv (idist, iseed, n, x) SLARNV returns a vector of random numbers from a uniform or normal distribution. subroutine zlarnv (idist, iseed, n, x) ZLARNV returns a vector of random numbers from a uniform or normal distribution.</p> <h2>Function Documentation</h2> <h3>subroutine clarnv (integer idist, integer, dimension( 4 ) iseed, integer n, complex, dimension( * ) x)</h3>
<p><b>CLARNV</b> returns a vector of random numbers from a uniform or normal distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARNV returns a vector of n random complex numbers from a uniform or
!&gt; normal distribution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDIST</i></p>
<pre>!&gt;          IDIST is INTEGER
!&gt;          Specifies the distribution of the random numbers:
!&gt;          = 1:  real and imaginary parts each uniform (0,1)
!&gt;          = 2:  real and imaginary parts each uniform (-1,1)
!&gt;          = 3:  real and imaginary parts each normal (0,1)
!&gt;          = 4:  uniformly distributed on the disc abs(z) &lt; 1
!&gt;          = 5:  uniformly distributed on the circle abs(z) = 1
!&gt; </pre>
<p><i>ISEED</i></p>

<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (N)
!&gt;          The generated random numbers.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine calls the auxiliary routine SLARUV to generate random
!&gt;  real numbers from a uniform (0,1) distribution, in batches of up to
!&gt;  128 using vectorisable code. The Box-Muller method is used to
!&gt;  transform numbers from a uniform to a normal distribution.
!&gt; </pre> <h3>subroutine dlarnv (integer idist, integer, dimension( 4 ) iseed, integer n, double precision, dimension( * ) x)</h3>
<p><b>DLARNV</b> returns a vector of random numbers from a uniform or normal distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARNV returns a vector of n random real numbers from a uniform or
!&gt; normal distribution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDIST</i></p>
<pre>!&gt;          IDIST is INTEGER
!&gt;          Specifies the distribution of the random numbers:
!&gt;          = 1:  uniform (0,1)
!&gt;          = 2:  uniform (-1,1)
!&gt;          = 3:  normal (0,1)
!&gt; </pre>
<p><i>ISEED</i></p>

<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated.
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
!&gt;  This routine calls the auxiliary routine DLARUV to generate random
!&gt;  real numbers from a uniform (0,1) distribution, in batches of up to
!&gt;  128 using vectorisable code. The Box-Muller method is used to
!&gt;  transform numbers from a uniform to a normal distribution.
!&gt; </pre> <h3>subroutine slarnv (integer idist, integer, dimension( 4 ) iseed, integer n, real, dimension( * ) x)</h3>
<p><b>SLARNV</b> returns a vector of random numbers from a uniform or normal distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARNV returns a vector of n random real numbers from a uniform or
!&gt; normal distribution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDIST</i></p>
<pre>!&gt;          IDIST is INTEGER
!&gt;          Specifies the distribution of the random numbers:
!&gt;          = 1:  uniform (0,1)
!&gt;          = 2:  uniform (-1,1)
!&gt;          = 3:  normal (0,1)
!&gt; </pre>
<p><i>ISEED</i></p>

<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated.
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
!&gt;  This routine calls the auxiliary routine SLARUV to generate random
!&gt;  real numbers from a uniform (0,1) distribution, in batches of up to
!&gt;  128 using vectorisable code. The Box-Muller method is used to
!&gt;  transform numbers from a uniform to a normal distribution.
!&gt; </pre> <h3>subroutine zlarnv (integer idist, integer, dimension( 4 ) iseed, integer n, complex*16, dimension( * ) x)</h3>
<p><b>ZLARNV</b> returns a vector of random numbers from a uniform or normal distribution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARNV returns a vector of n random complex numbers from a uniform or
!&gt; normal distribution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IDIST</i></p>
<pre>!&gt;          IDIST is INTEGER
!&gt;          Specifies the distribution of the random numbers:
!&gt;          = 1:  real and imaginary parts each uniform (0,1)
!&gt;          = 2:  real and imaginary parts each uniform (-1,1)
!&gt;          = 3:  real and imaginary parts each normal (0,1)
!&gt;          = 4:  uniformly distributed on the disc abs(z) &lt; 1
!&gt;          = 5:  uniformly distributed on the circle abs(z) = 1
!&gt; </pre>
<p><i>ISEED</i></p>

<pre>!&gt;          ISEED is INTEGER array, dimension (4)
!&gt;          On entry, the seed of the random number generator; the array
!&gt;          elements must be between 0 and 4095, and ISEED(4) must be
!&gt;          odd.
!&gt;          On exit, the seed is updated.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of random numbers to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (N)
!&gt;          The generated random numbers.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  This routine calls the auxiliary routine DLARUV to generate random
!&gt;  real numbers from a uniform (0,1) distribution, in batches of up to
!&gt;  128 using vectorisable code. The Box-Muller method is used to
!&gt;  transform numbers from a uniform to a normal distribution.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
