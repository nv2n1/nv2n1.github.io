---
title: "hpmv(3)"
name: "hpmv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpmv/"
description: "hpmv – {hp,sp}mv: Hermitian/symmetric matrix-vector multiply"
---

<p>hpmv – {hp,sp}mv: Hermitian/symmetric matrix-vector multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpmv (uplo, n, alpha, ap, x, incx, beta, y, incy) CHPMV subroutine dspmv (uplo, n, alpha, ap, x, incx, beta, y, incy) DSPMV subroutine sspmv (uplo, n, alpha, ap, x, incx, beta, y, incy) SSPMV subroutine zhpmv (uplo, n, alpha, ap, x, incx, beta, y, incy) ZHPMV subroutine cspmv (uplo, n, alpha, ap, x, incx, beta, y, incy) CSPMV computes a matrix-vector product for complex vectors using a complex symmetric packed matrix subroutine zspmv (uplo, n, alpha, ap, x, incx, beta, y, incy) ZSPMV computes a matrix-vector product for complex vectors using a complex symmetric packed matrix</p> <h2>Function Documentation</h2> <h3>subroutine chpmv (character uplo, integer n, complex alpha, complex, dimension(*) ap, complex, dimension(*) x, integer incx, complex beta, complex, dimension(*) y, integer incy)</h3>
<p><b>CHPMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element vector x.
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
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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
!&gt; </pre> <h3>subroutine cspmv (character uplo, integer n, complex alpha, complex, dimension( * ) ap, complex, dimension( * ) x, integer incx, complex beta, complex, dimension( * ) y, integer incy)</h3>
<p><b>CSPMV</b> computes a matrix-vector product for complex vectors using a complex symmetric packed matrix</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension at least
!&gt;           ( ( N*( N + 1 ) )/2 ).
!&gt;           Before entry, with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry, with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the N-
!&gt;           element vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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

<p>NAG Ltd.</p> <h3>subroutine dspmv (character uplo, integer n, double precision alpha, double precision, dimension(*) ap, double precision, dimension(*) x, integer incx, double precision beta, double precision, dimension(*) y, integer incy)</h3>
<p><b>DSPMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element vector x.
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
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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
!&gt; </pre> <h3>subroutine sspmv (character uplo, integer n, real alpha, real, dimension(*) ap, real, dimension(*) x, integer incx, real beta, real, dimension(*) y, integer incy)</h3>
<p><b>SSPMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element vector x.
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
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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
!&gt; </pre> <h3>subroutine zhpmv (character uplo, integer n, complex*16 alpha, complex*16, dimension(*) ap, complex*16, dimension(*) x, integer incx, complex*16 beta, complex*16, dimension(*) y, integer incy)</h3>
<p><b>ZHPMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element vector x.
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
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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
!&gt; </pre> <h3>subroutine zspmv (character uplo, integer n, complex*16 alpha, complex*16, dimension( * ) ap, complex*16, dimension( * ) x, integer incx, complex*16 beta, complex*16, dimension( * ) y, integer incy)</h3>
<p><b>ZSPMV</b> computes a matrix-vector product for complex vectors using a complex symmetric packed matrix</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPMV  performs the matrix-vector operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix, supplied in packed form.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the matrix A is supplied in the packed
!&gt;           array AP as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  supplied in AP.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension at least
!&gt;           ( ( N*( N + 1 ) )/2 ).
!&gt;           Before entry, with UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on.
!&gt;           Before entry, with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCX ) ).
!&gt;           Before entry, the incremented array X must contain the N-
!&gt;           element vector x.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16
!&gt;           On entry, BETA specifies the scalar beta. When BETA is
!&gt;           supplied as zero then Y need not be set on input.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( N - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the n
!&gt;           element vector y. On exit, Y is overwritten by the updated
!&gt;           vector y.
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
