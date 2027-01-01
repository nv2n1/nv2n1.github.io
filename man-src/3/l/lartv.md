---
title: "lartv(3)"
name: "lartv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lartv/"
description: "lartv – lartv: apply vector of plane rotations to vectors"
---

<p>lartv – lartv: apply vector of plane rotations to vectors</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clartv (n, x, incx, y, incy, c, s, incc) CLARTV applies a vector of plane rotations with real cosines and complex sines to the elements of a pair of vectors. subroutine dlartv (n, x, incx, y, incy, c, s, incc) DLARTV applies a vector of plane rotations with real cosines and real sines to the elements of a pair of vectors. subroutine slartv (n, x, incx, y, incy, c, s, incc) SLARTV applies a vector of plane rotations with real cosines and real sines to the elements of a pair of vectors. subroutine zlartv (n, x, incx, y, incy, c, s, incc) ZLARTV applies a vector of plane rotations with real cosines and complex sines to the elements of a pair of vectors.</p> <h2>Function Documentation</h2> <h3>subroutine clartv (integer n, complex, dimension( * ) x, integer incx, complex, dimension( * ) y, integer incy, real, dimension( * ) c, complex, dimension( * ) s, integer incc)</h3>
<p><b>CLARTV</b> applies a vector of plane rotations with real cosines and complex sines to the elements of a pair of vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARTV applies a vector of complex plane rotations with real cosines
!&gt; to elements of the complex vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i) ) := (        c(i)   s(i) ) ( x(i) )
!&gt;    ( y(i) )    ( -conjg(s(i))  c(i) ) ( y(i) )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          The vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (1+(N-1)*INCY)
!&gt;          The vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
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

<p>NAG Ltd.</p> <h3>subroutine dlartv (integer n, double precision, dimension( * ) x, integer incx, double precision, dimension( * ) y, integer incy, double precision, dimension( * ) c, double precision, dimension( * ) s, integer incc)</h3>
<p><b>DLARTV</b> applies a vector of plane rotations with real cosines and real sines to the elements of a pair of vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARTV applies a vector of real plane rotations to elements of the
!&gt; real vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i) ) := (  c(i)  s(i) ) ( x(i) )
!&gt;    ( y(i) )    ( -s(i)  c(i) ) ( y(i) )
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
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          The vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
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

<p>NAG Ltd.</p> <h3>subroutine slartv (integer n, real, dimension( * ) x, integer incx, real, dimension( * ) y, integer incy, real, dimension( * ) c, real, dimension( * ) s, integer incc)</h3>
<p><b>SLARTV</b> applies a vector of plane rotations with real cosines and real sines to the elements of a pair of vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARTV applies a vector of real plane rotations to elements of the
!&gt; real vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i) ) := (  c(i)  s(i) ) ( x(i) )
!&gt;    ( y(i) )    ( -s(i)  c(i) ) ( y(i) )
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
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          The vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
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

<p>NAG Ltd.</p> <h3>subroutine zlartv (integer n, complex*16, dimension( * ) x, integer incx, complex*16, dimension( * ) y, integer incy, double precision, dimension( * ) c, complex*16, dimension( * ) s, integer incc)</h3>
<p><b>ZLARTV</b> applies a vector of plane rotations with real cosines and complex sines to the elements of a pair of vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARTV applies a vector of complex plane rotations with real cosines
!&gt; to elements of the complex vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    ( x(i) ) := (        c(i)   s(i) ) ( x(i) )
!&gt;    ( y(i) )    ( -conjg(s(i))  c(i) ) ( y(i) )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be applied.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          The vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (1+(N-1)*INCY)
!&gt;          The vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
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
