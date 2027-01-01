---
title: "lar2v(3)"
name: "lar2v"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lar2v/"
description: "lar2v – lar2v: apply vector of plane rotations to 2x2 matrices"
---

<p>lar2v – lar2v: apply vector of plane rotations to 2x2 matrices</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clar2v (n, x, y, z, incx, c, s, incc) CLAR2V applies a vector of plane rotations with real cosines and complex sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices. subroutine dlar2v (n, x, y, z, incx, c, s, incc) DLAR2V applies a vector of plane rotations with real cosines and real sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices. subroutine slar2v (n, x, y, z, incx, c, s, incc) SLAR2V applies a vector of plane rotations with real cosines and real sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices. subroutine zlar2v (n, x, y, z, incx, c, s, incc) ZLAR2V applies a vector of plane rotations with real cosines and complex sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices.</p> <h2>Function Documentation</h2> <h3>subroutine clar2v (integer n, complex, dimension( * ) x, complex, dimension( * ) y, complex, dimension( * ) z, integer incx, real, dimension( * ) c, complex, dimension( * ) s, integer incc)</h3>
<p><b>CLAR2V</b> applies a vector of plane rotations with real cosines and complex sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAR2V applies a vector of complex plane rotations with real cosines
!&gt; from both sides to a sequence of 2-by-2 complex Hermitian matrices,
!&gt; defined by the elements of the vectors x, y and z. For i = 1,2,...,n
!&gt;
!&gt;    (       x(i)  z(i) ) :=
!&gt;    ( conjg(z(i)) y(i) )
!&gt;
!&gt;      (  c(i) conjg(s(i)) ) (       x(i)  z(i) ) ( c(i) -conjg(s(i)) )
!&gt;      ( -s(i)       c(i)  ) ( conjg(z(i)) y(i) ) ( s(i)        c(i)  )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          The vector x; the elements of x are assumed to be real.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          The vector y; the elements of y are assumed to be real.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          The vector z.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X, Y and Z. INCX &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX array, dimension (1+(N-1)*INCC)
!&gt;          The sines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C and S. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlar2v (integer n, double precision, dimension( * ) x, double precision, dimension( * ) y, double precision, dimension( * ) z, integer incx, double precision, dimension( * ) c, double precision, dimension( * ) s, integer incc)</h3>
<p><b>DLAR2V</b> applies a vector of plane rotations with real cosines and real sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAR2V applies a vector of real plane rotations from both sides to
!&gt; a sequence of 2-by-2 real symmetric matrices, defined by the elements
!&gt; of the vectors x, y and z. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i)  z(i) ) := (  c(i)  s(i) ) ( x(i)  z(i) ) ( c(i) -s(i) )
!&gt;    ( z(i)  y(i) )    ( -s(i)  c(i) ) ( z(i)  y(i) ) ( s(i)  c(i) )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector x.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector y.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector z.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X, Y and Z. INCX &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (1+(N-1)*INCC)
!&gt;          The sines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C and S. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slar2v (integer n, real, dimension( * ) x, real, dimension( * ) y, real, dimension( * ) z, integer incx, real, dimension( * ) c, real, dimension( * ) s, integer incc)</h3>
<p><b>SLAR2V</b> applies a vector of plane rotations with real cosines and real sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLAR2V applies a vector of real plane rotations from both sides to
!&gt; a sequence of 2-by-2 real symmetric matrices, defined by the elements
!&gt; of the vectors x, y and z. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i)  z(i) ) := (  c(i)  s(i) ) ( x(i)  z(i) ) ( c(i) -s(i) )
!&gt;    ( z(i)  y(i) )    ( -s(i)  c(i) ) ( z(i)  y(i) ) ( s(i)  c(i) )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector x.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector y.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          The vector z.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X, Y and Z. INCX &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (1+(N-1)*INCC)
!&gt;          The sines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C and S. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlar2v (integer n, complex*16, dimension( * ) x, complex*16, dimension( * ) y, complex*16, dimension( * ) z, integer incx, double precision, dimension( * ) c, complex*16, dimension( * ) s, integer incc)</h3>
<p><b>ZLAR2V</b> applies a vector of plane rotations with real cosines and complex sines from both sides to a sequence of 2-by-2 symmetric/Hermitian matrices.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLAR2V applies a vector of complex plane rotations with real cosines
!&gt; from both sides to a sequence of 2-by-2 complex Hermitian matrices,
!&gt; defined by the elements of the vectors x, y and z. For i = 1,2,...,n
!&gt;
!&gt;    (       x(i)  z(i) ) :=
!&gt;    ( conjg(z(i)) y(i) )
!&gt;
!&gt;      (  c(i) conjg(s(i)) ) (       x(i)  z(i) ) ( c(i) -conjg(s(i)) )
!&gt;      ( -s(i)       c(i)  ) ( conjg(z(i)) y(i) ) ( s(i)        c(i)  )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          The vector x; the elements of x are assumed to be real.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          The vector y; the elements of y are assumed to be real.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          The vector z.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X, Y and Z. INCX &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is COMPLEX*16 array, dimension (1+(N-1)*INCC)
!&gt;          The sines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C and S. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
