---
title: "largv(3)"
name: "largv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-largv/"
description: "largv – largv: generate vector of plane rotations"
---

<p>largv – largv: generate vector of plane rotations</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clargv (n, x, incx, y, incy, c, incc) CLARGV generates a vector of plane rotations with real cosines and complex sines. subroutine dlargv (n, x, incx, y, incy, c, incc) DLARGV generates a vector of plane rotations with real cosines and real sines. subroutine slargv (n, x, incx, y, incy, c, incc) SLARGV generates a vector of plane rotations with real cosines and real sines. subroutine zlargv (n, x, incx, y, incy, c, incc) ZLARGV generates a vector of plane rotations with real cosines and complex sines.</p> <h2>Function Documentation</h2> <h3>subroutine clargv (integer n, complex, dimension( * ) x, integer incx, complex, dimension( * ) y, integer incy, real, dimension( * ) c, integer incc)</h3>
<p><b>CLARGV</b> generates a vector of plane rotations with real cosines and complex sines.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARGV generates a vector of complex plane rotations with real
!&gt; cosines, determined by elements of the complex vectors x and y.
!&gt; For i = 1,2,...,n
!&gt;
!&gt;    (        c(i)   s(i) ) ( x(i) ) = ( r(i) )
!&gt;    ( -conjg(s(i))  c(i) ) ( y(i) ) = (   0  )
!&gt;
!&gt;    where c(i)**2 + ABS(s(i))**2 = 1
!&gt;
!&gt; The following conventions are used (these are the same as in CLARTG,
!&gt; but differ from the BLAS1 routine CROTG):
!&gt;    If y(i)=0, then c(i)=1 and s(i)=0.
!&gt;    If x(i)=0, then c(i)=0 and s(i) is chosen so that r(i) is real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          On entry, the vector x.
!&gt;          On exit, x(i) is overwritten by r(i), for i = 1,...,n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (1+(N-1)*INCY)
!&gt;          On entry, the vector y.
!&gt;          On exit, the sines of the plane rotations.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  6-6-96 - Modified with a new algorithm by W. Kahan and J. Demmel
!&gt;
!&gt;  This version has a few statements commented out for thread safety
!&gt;  (machine parameters are computed on each entry). 10 feb 03, SJH.
!&gt; </pre> <h3>subroutine dlargv (integer n, double precision, dimension( * ) x, integer incx, double precision, dimension( * ) y, integer incy, double precision, dimension( * ) c, integer incc)</h3>
<p><b>DLARGV</b> generates a vector of plane rotations with real cosines and real sines.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARGV generates a vector of real plane rotations, determined by
!&gt; elements of the real vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    (  c(i)  s(i) ) ( x(i) ) = ( a(i) )
!&gt;    ( -s(i)  c(i) ) ( y(i) ) = (   0  )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          On entry, the vector x.
!&gt;          On exit, x(i) is overwritten by a(i), for i = 1,...,n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          On entry, the vector y.
!&gt;          On exit, the sines of the plane rotations.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slargv (integer n, real, dimension( * ) x, integer incx, real, dimension( * ) y, integer incy, real, dimension( * ) c, integer incc)</h3>
<p><b>SLARGV</b> generates a vector of plane rotations with real cosines and real sines.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARGV generates a vector of real plane rotations, determined by
!&gt; elements of the real vectors x and y. For i = 1,2,...,n
!&gt;
!&gt;    (  c(i)  s(i) ) ( x(i) ) = ( a(i) )
!&gt;    ( -s(i)  c(i) ) ( y(i) ) = (   0  )
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          On entry, the vector x.
!&gt;          On exit, x(i) is overwritten by a(i), for i = 1,...,n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          On entry, the vector y.
!&gt;          On exit, the sines of the plane rotations.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlargv (integer n, complex*16, dimension( * ) x, integer incx, complex*16, dimension( * ) y, integer incy, double precision, dimension( * ) c, integer incc)</h3>
<p><b>ZLARGV</b> generates a vector of plane rotations with real cosines and complex sines.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARGV generates a vector of complex plane rotations with real
!&gt; cosines, determined by elements of the complex vectors x and y.
!&gt; For i = 1,2,...,n
!&gt;
!&gt;    (        c(i)   s(i) ) ( x(i) ) = ( r(i) )
!&gt;    ( -conjg(s(i))  c(i) ) ( y(i) ) = (   0  )
!&gt;
!&gt;    where c(i)**2 + ABS(s(i))**2 = 1
!&gt;
!&gt; The following conventions are used (these are the same as in ZLARTG,
!&gt; but differ from the BLAS1 routine ZROTG):
!&gt;    If y(i)=0, then c(i)=1 and s(i)=0.
!&gt;    If x(i)=0, then c(i)=0 and s(i) is chosen so that r(i) is real.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The number of plane rotations to be generated.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          On entry, the vector x.
!&gt;          On exit, x(i) is overwritten by r(i), for i = 1,...,n.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (1+(N-1)*INCY)
!&gt;          On entry, the vector y.
!&gt;          On exit, the sines of the plane rotations.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (1+(N-1)*INCC)
!&gt;          The cosines of the plane rotations.
!&gt; </pre>
<p><i>INCC</i></p>

<pre>!&gt;          INCC is INTEGER
!&gt;          The increment between elements of C. INCC &gt; 0.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  6-6-96 - Modified with a new algorithm by W. Kahan and J. Demmel
!&gt;
!&gt;  This version has a few statements commented out for thread safety
!&gt;  (machine parameters are computed on each entry). 10 feb 03, SJH.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
