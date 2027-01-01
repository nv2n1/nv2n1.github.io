---
title: "ger(3)"
name: "ger"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ger/"
description: "ger – ger: general matrix rank-1 update"
---

<p>ger – ger: general matrix rank-1 update</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgerc (m, n, alpha, x, incx, y, incy, a, lda) CGERC subroutine cgeru (m, n, alpha, x, incx, y, incy, a, lda) CGERU subroutine dger (m, n, alpha, x, incx, y, incy, a, lda) DGER subroutine sger (m, n, alpha, x, incx, y, incy, a, lda) SGER subroutine zgerc (m, n, alpha, x, incx, y, incy, a, lda) ZGERC subroutine zgeru (m, n, alpha, x, incx, y, incy, a, lda) ZGERU</p> <h2>Function Documentation</h2> <h3>subroutine cgerc (integer m, integer n, complex alpha, complex, dimension(*) x, integer incx, complex, dimension(*) y, integer incy, complex, dimension(lda,*) a, integer lda)</h3>
<p><b>CGERC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGERC  performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**H + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine cgeru (integer m, integer n, complex alpha, complex, dimension(*) x, integer incx, complex, dimension(*) y, integer incy, complex, dimension(lda,*) a, integer lda)</h3>
<p><b>CGERU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGERU  performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**T + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine dger (integer m, integer n, double precision alpha, double precision, dimension(*) x, integer incx, double precision, dimension(*) y, integer incy, double precision, dimension(lda,*) a, integer lda)</h3>
<p><b>DGER</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGER   performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**T + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine sger (integer m, integer n, real alpha, real, dimension(*) x, integer incx, real, dimension(*) y, integer incy, real, dimension(lda,*) a, integer lda)</h3>
<p><b>SGER</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGER   performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**T + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine zgerc (integer m, integer n, complex*16 alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(*) y, integer incy, complex*16, dimension(lda,*) a, integer lda)</h3>
<p><b>ZGERC</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGERC  performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**H + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine zgeru (integer m, integer n, complex*16 alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(*) y, integer incy, complex*16, dimension(lda,*) a, integer lda)</h3>
<p><b>ZGERU</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGERU  performs the rank 1 operation
!&gt;
!&gt;    A := alpha*x*y**T + A,
!&gt;
!&gt; where alpha is a scalar, x is an m element vector, y is an n element
!&gt; vector and A is an m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the m
!&gt;           element vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients. On exit, A is
!&gt;           overwritten by the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
