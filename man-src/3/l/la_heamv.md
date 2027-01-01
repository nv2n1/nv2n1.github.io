---
title: "la_heamv(3)"
name: "la_heamv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_heamv/"
description: "la_heamv – la_heamv: matrix-vector multiply |A| * |x|, Hermitian/symmetric"
---

<p>la_heamv – la_heamv: matrix-vector multiply |A| * |x|, Hermitian/symmetric</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cla_heamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) CLA_HEAMV computes a matrix-vector product using a Hermitian indefinite matrix to calculate error bounds. subroutine cla_syamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) CLA_SYAMV computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds. subroutine dla_syamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) DLA_SYAMV computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds. subroutine sla_syamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) SLA_SYAMV computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds. subroutine zla_heamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) ZLA_HEAMV computes a matrix-vector product using a Hermitian indefinite matrix to calculate error bounds. subroutine zla_syamv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) ZLA_SYAMV computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds.</p> <h2>Function Documentation</h2> <h3>subroutine cla_heamv (integer uplo, integer n, real alpha, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) x, integer incx, real beta, real, dimension( * ) y, integer incy)</h3>
<p><b>CLA_HEAMV</b> computes a matrix-vector product using a Hermitian indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h3>subroutine cla_syamv (integer uplo, integer n, real alpha, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) x, integer incx, real beta, real, dimension( * ) y, integer incy)</h3>
<p><b>CLA_SYAMV</b> computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h3>subroutine dla_syamv (integer uplo, integer n, double precision alpha, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) x, integer incx, double precision beta, double precision, dimension( * ) y, integer incy)</h3>
<p><b>DLA_SYAMV</b> computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h3>subroutine sla_syamv (integer uplo, integer n, real alpha, real, dimension( lda, * ) a, integer lda, real, dimension( * ) x, integer incx, real beta, real, dimension( * ) y, integer incy)</h3>
<p><b>SLA_SYAMV</b> computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h3>subroutine zla_heamv (integer uplo, integer n, double precision alpha, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) x, integer incx, double precision beta, double precision, dimension( * ) y, integer incy)</h3>
<p><b>ZLA_HEAMV</b> computes a matrix-vector product using a Hermitian indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h3>subroutine zla_syamv (integer uplo, integer n, double precision alpha, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) x, integer incx, double precision beta, double precision, dimension( * ) y, integer incy)</h3>
<p><b>ZLA_SYAMV</b> computes a matrix-vector product using a symmetric indefinite matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_SYAMV  performs the matrix-vector operation
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; n by n symmetric matrix.
!&gt;
!&gt; This function is primarily used in calculating error bounds.
!&gt; To protect against underflow during evaluation, components in
!&gt; the resulting vector are perturbed away from zero by (N+1)
!&gt; times the underflow threshold.  To prevent unnecessarily large
!&gt; errors for block-structure embedded in general matrices,
!&gt;  zero components are not perturbed.  A zero
!&gt; entry is considered  if all multiplications involved
!&gt; in computing that entry have at least one zero multiplicand.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is INTEGER
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = BLAS_UPPER   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = BLAS_LOWER   Only the lower triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION .
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, n ).
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) )
!&gt;           Before entry, the incremented array X must contain the
!&gt;           vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION .
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) )
!&gt;           Before entry with BETA non-zero, the incremented array Y
!&gt;           must contain the vector y. On exit, Y is overwritten by the
!&gt;           updated vector y.
!&gt; </pre>
<p><i>INCY</i></p>

<pre>!&gt;          INCY is INTEGER
!&gt;           On entry, INCY specifies the increment for the elements of
!&gt;           Y. INCY must not be zero.
!&gt;           Unchanged on exit.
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
!&gt;  -- Modified for the absolute-value product, April 2006
!&gt;     Jason Riedy, UC Berkeley
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
