---
title: "gemv(3)"
name: "gemv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gemv/"
description: "gemv – gemv: general matrix-vector multiply"
---

<p>gemv – gemv: general matrix-vector multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgemv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) CGEMV subroutine dgemv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) DGEMV subroutine sgemv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) SGEMV subroutine zgemv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) ZGEMV</p> <h2>Function Documentation</h2> <h3>subroutine cgemv (character trans, integer m, integer n, complex alpha, complex, dimension(lda,*) a, integer lda, complex, dimension(*) x, integer incx, complex beta, complex, dimension(*) y, integer incy)</h3>
<p><b>CGEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEMV performs one of the matrix-vector operations
!&gt;
!&gt;    y := alpha*A*x + beta*y,   or   y := alpha*A**T*x + beta*y,   or
!&gt;
!&gt;    y := alpha*A**H*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   y := alpha*A*x + beta*y.
!&gt;
!&gt;              TRANS = 'T' or 't'   y := alpha*A**T*x + beta*y.
!&gt;
!&gt;              TRANS = 'C' or 'c'   y := alpha*A**H*x + beta*y.
!&gt; </pre>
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCY ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ) otherwise.
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt;           If either m or n is zero, then Y not referenced and the function
!&gt;           performs a quick return.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;  The vector and matrix arguments are not referenced when N = 0, or M = 0
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine dgemv (character trans, integer m, integer n, double precision alpha, double precision, dimension(lda,*) a, integer lda, double precision, dimension(*) x, integer incx, double precision beta, double precision, dimension(*) y, integer incy)</h3>
<p><b>DGEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEMV  performs one of the matrix-vector operations
!&gt;
!&gt;    y := alpha*A*x + beta*y,   or   y := alpha*A**T*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   y := alpha*A*x + beta*y.
!&gt;
!&gt;              TRANS = 'T' or 't'   y := alpha*A**T*x + beta*y.
!&gt;
!&gt;              TRANS = 'C' or 'c'   y := alpha*A**T*x + beta*y.
!&gt; </pre>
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION.
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCY ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ) otherwise.
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt;           If either m or n is zero, then Y not referenced and the function
!&gt;           performs a quick return.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;  The vector and matrix arguments are not referenced when N = 0, or M = 0
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine sgemv (character trans, integer m, integer n, real alpha, real, dimension(lda,*) a, integer lda, real, dimension(*) x, integer incx, real beta, real, dimension(*) y, integer incy)</h3>
<p><b>SGEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEMV  performs one of the matrix-vector operations
!&gt;
!&gt;    y := alpha*A*x + beta*y,   or   y := alpha*A**T*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   y := alpha*A*x + beta*y.
!&gt;
!&gt;              TRANS = 'T' or 't'   y := alpha*A**T*x + beta*y.
!&gt;
!&gt;              TRANS = 'C' or 'c'   y := alpha*A**T*x + beta*y.
!&gt; </pre>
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCY ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ) otherwise.
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt;           If either m or n is zero, then Y not referenced and the function
!&gt;           performs a quick return.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;  The vector and matrix arguments are not referenced when N = 0, or M = 0
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h3>subroutine zgemv (character trans, integer m, integer n, complex*16 alpha, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(*) x, integer incx, complex*16 beta, complex*16, dimension(*) y, integer incy)</h3>
<p><b>ZGEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEMV  performs one of the matrix-vector operations
!&gt;
!&gt;    y := alpha*A*x + beta*y,   or   y := alpha*A**T*x + beta*y,   or
!&gt;
!&gt;    y := alpha*A**H*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   y := alpha*A*x + beta*y.
!&gt;
!&gt;              TRANS = 'T' or 't'   y := alpha*A**T*x + beta*y.
!&gt;
!&gt;              TRANS = 'C' or 'c'   y := alpha*A**H*x + beta*y.
!&gt; </pre>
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( m - 1 )*abs( INCY ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ) otherwise.
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt;           If either m or n is zero, then Y not referenced and the function
!&gt;           performs a quick return.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Level 2 Blas routine.
!&gt;  The vector and matrix arguments are not referenced when N = 0, or M = 0
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
