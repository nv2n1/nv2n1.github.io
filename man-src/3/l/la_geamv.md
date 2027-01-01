---
title: "la_geamv(3)"
name: "la_geamv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_geamv/"
description: "la_geamv – la_geamv: matrix-vector multiply |A| * |x|, general"
---

<p>la_geamv – la_geamv: matrix-vector multiply |A| * |x|, general</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cla_geamv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) CLA_GEAMV computes a matrix-vector product using a general matrix to calculate error bounds. subroutine dla_geamv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) DLA_GEAMV computes a matrix-vector product using a general matrix to calculate error bounds. subroutine sla_geamv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) SLA_GEAMV computes a matrix-vector product using a general matrix to calculate error bounds. subroutine zla_geamv (trans, m, n, alpha, a, lda, x, incx, beta, y, incy) ZLA_GEAMV computes a matrix-vector product using a general matrix to calculate error bounds.</p> <h2>Function Documentation</h2> <h3>subroutine cla_geamv (integer trans, integer m, integer n, real alpha, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) x, integer incx, real beta, real, dimension( * ) y, integer incy)</h3>
<p><b>CLA_GEAMV</b> computes a matrix-vector product using a general matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_GEAMV  performs one of the matrix-vector operations
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;    or   y := alpha*abs(A)**T*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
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
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is INTEGER
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;             BLAS_NO_TRANS      y := alpha*abs(A)*abs(x) + beta*abs(y)
!&gt;             BLAS_TRANS         y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;             BLAS_CONJ_TRANS    y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,n)
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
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

<pre>!&gt;          BETA is REAL
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension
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
!&gt;           Unchanged on exit.
!&gt;
!&gt;  Level 2 Blas routine.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dla_geamv (integer trans, integer m, integer n, double precision alpha, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) x, integer incx, double precision beta, double precision, dimension( * ) y, integer incy)</h3>
<p><b>DLA_GEAMV</b> computes a matrix-vector product using a general matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLA_GEAMV  performs one of the matrix-vector operations
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;    or   y := alpha*abs(A)**T*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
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
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is INTEGER
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;             BLAS_NO_TRANS      y := alpha*abs(A)*abs(x) + beta*abs(y)
!&gt;             BLAS_TRANS         y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;             BLAS_CONJ_TRANS    y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, n )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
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

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array,
!&gt;           dimension at least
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
!&gt;           Unchanged on exit.
!&gt;
!&gt;  Level 2 Blas routine.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sla_geamv (integer trans, integer m, integer n, real alpha, real, dimension( lda, * ) a, integer lda, real, dimension( * ) x, integer incx, real beta, real, dimension( * ) y, integer incy)</h3>
<p><b>SLA_GEAMV</b> computes a matrix-vector product using a general matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLA_GEAMV  performs one of the matrix-vector operations
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;    or   y := alpha*abs(A)**T*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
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
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is INTEGER
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;             BLAS_NO_TRANS      y := alpha*abs(A)*abs(x) + beta*abs(y)
!&gt;             BLAS_TRANS         y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;             BLAS_CONJ_TRANS    y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, n )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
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

<pre>!&gt;          BETA is REAL
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array,
!&gt;           dimension at least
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
!&gt;           Unchanged on exit.
!&gt;
!&gt;  Level 2 Blas routine.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zla_geamv (integer trans, integer m, integer n, double precision alpha, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) x, integer incx, double precision beta, double precision, dimension( * ) y, integer incy)</h3>
<p><b>ZLA_GEAMV</b> computes a matrix-vector product using a general matrix to calculate error bounds.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_GEAMV  performs one of the matrix-vector operations
!&gt;
!&gt;         y := alpha*abs(A)*abs(x) + beta*abs(y),
!&gt;    or   y := alpha*abs(A)**T*abs(x) + beta*abs(y),
!&gt;
!&gt; where alpha and beta are scalars, x and y are vectors and A is an
!&gt; m by n matrix.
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
<p><i>TRANS</i></p>
<pre>!&gt;          TRANS is INTEGER
!&gt;           On entry, TRANS specifies the operation to be performed as
!&gt;           follows:
!&gt;
!&gt;             BLAS_NO_TRANS      y := alpha*abs(A)*abs(x) + beta*abs(y)
!&gt;             BLAS_TRANS         y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;             BLAS_CONJ_TRANS    y := alpha*abs(A**T)*abs(x) + beta*abs(y)
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of the matrix A.
!&gt;           M must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, n )
!&gt;           Before entry, the leading m by n part of the array A must
!&gt;           contain the matrix of coefficients.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ) when TRANS = 'N' or 'n'
!&gt;           and at least
!&gt;           ( 1 + ( m - 1 )*abs( INCX ) ) otherwise.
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

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension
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
!&gt;           Unchanged on exit.
!&gt;
!&gt;  Level 2 Blas routine.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
