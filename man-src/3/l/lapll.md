---
title: "lapll(3)"
name: "lapll"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lapll/"
description: "lapll – lapll: linear dependence of 2 vectors"
---

<p>lapll – lapll: linear dependence of 2 vectors</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clapll (n, x, incx, y, incy, ssmin) CLAPLL measures the linear dependence of two vectors. subroutine dlapll (n, x, incx, y, incy, ssmin) DLAPLL measures the linear dependence of two vectors. subroutine slapll (n, x, incx, y, incy, ssmin) SLAPLL measures the linear dependence of two vectors. subroutine zlapll (n, x, incx, y, incy, ssmin) ZLAPLL measures the linear dependence of two vectors.</p> <h2>Function Documentation</h2> <h3>subroutine clapll (integer n, complex, dimension( * ) x, integer incx, complex, dimension( * ) y, integer incy, real ssmin)</h3>
<p><b>CLAPLL</b> measures the linear dependence of two vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given two column vectors X and Y, let
!&gt;
!&gt;                      A = ( X Y ).
!&gt;
!&gt; The subroutine first computes the QR factorization of A = Q*R,
!&gt; and then computes the SVD of the 2-by-2 upper triangular matrix R.
!&gt; The smaller singular value of R is returned in SSMIN, which is used
!&gt; as the measurement of the linear dependency of the vectors X and Y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vectors X and Y.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (1+(N-1)*INCX)
!&gt;          On entry, X contains the N-vector X.
!&gt;          On exit, X is overwritten.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (1+(N-1)*INCY)
!&gt;          On entry, Y contains the N-vector Y.
!&gt;          On exit, Y is overwritten.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is REAL
!&gt;          The smallest singular value of the N-by-2 matrix A = ( X Y ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlapll (integer n, double precision, dimension( * ) x, integer incx, double precision, dimension( * ) y, integer incy, double precision ssmin)</h3>
<p><b>DLAPLL</b> measures the linear dependence of two vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given two column vectors X and Y, let
!&gt;
!&gt;                      A = ( X Y ).
!&gt;
!&gt; The subroutine first computes the QR factorization of A = Q*R,
!&gt; and then computes the SVD of the 2-by-2 upper triangular matrix R.
!&gt; The smaller singular value of R is returned in SSMIN, which is used
!&gt; as the measurement of the linear dependency of the vectors X and Y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vectors X and Y.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          On entry, X contains the N-vector X.
!&gt;          On exit, X is overwritten.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          On entry, Y contains the N-vector Y.
!&gt;          On exit, Y is overwritten.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is DOUBLE PRECISION
!&gt;          The smallest singular value of the N-by-2 matrix A = ( X Y ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slapll (integer n, real, dimension( * ) x, integer incx, real, dimension( * ) y, integer incy, real ssmin)</h3>
<p><b>SLAPLL</b> measures the linear dependence of two vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given two column vectors X and Y, let
!&gt;
!&gt;                      A = ( X Y ).
!&gt;
!&gt; The subroutine first computes the QR factorization of A = Q*R,
!&gt; and then computes the SVD of the 2-by-2 upper triangular matrix R.
!&gt; The smaller singular value of R is returned in SSMIN, which is used
!&gt; as the measurement of the linear dependency of the vectors X and Y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vectors X and Y.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array,
!&gt;                         dimension (1+(N-1)*INCX)
!&gt;          On entry, X contains the N-vector X.
!&gt;          On exit, X is overwritten.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array,
!&gt;                         dimension (1+(N-1)*INCY)
!&gt;          On entry, Y contains the N-vector Y.
!&gt;          On exit, Y is overwritten.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is REAL
!&gt;          The smallest singular value of the N-by-2 matrix A = ( X Y ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlapll (integer n, complex*16, dimension( * ) x, integer incx, complex*16, dimension( * ) y, integer incy, double precision ssmin)</h3>
<p><b>ZLAPLL</b> measures the linear dependence of two vectors.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Given two column vectors X and Y, let
!&gt;
!&gt;                      A = ( X Y ).
!&gt;
!&gt; The subroutine first computes the QR factorization of A = Q*R,
!&gt; and then computes the SVD of the 2-by-2 upper triangular matrix R.
!&gt; The smaller singular value of R is returned in SSMIN, which is used
!&gt; as the measurement of the linear dependency of the vectors X and Y.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The length of the vectors X and Y.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (1+(N-1)*INCX)
!&gt;          On entry, X contains the N-vector X.
!&gt;          On exit, X is overwritten.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;          The increment between successive elements of X. INCX &gt; 0.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (1+(N-1)*INCY)
!&gt;          On entry, Y contains the N-vector Y.
!&gt;          On exit, Y is overwritten.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;          The increment between successive elements of Y. INCY &gt; 0.
!&gt; </pre>
<p><i>SSMIN</i></p>

<pre>!&gt;          SSMIN is DOUBLE PRECISION
!&gt;          The smallest singular value of the N-by-2 matrix A = ( X Y ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
