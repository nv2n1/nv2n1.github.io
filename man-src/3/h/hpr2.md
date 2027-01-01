---
title: "hpr2(3)"
name: "hpr2"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpr2/"
description: "hpr2 – {hp,sp}r2: Hermitian/symmetric rank-2 update"
---

<p>hpr2 – {hp,sp}r2: Hermitian/symmetric rank-2 update</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpr2 (uplo, n, alpha, x, incx, y, incy, ap) CHPR2 subroutine dspr2 (uplo, n, alpha, x, incx, y, incy, ap) DSPR2 subroutine sspr2 (uplo, n, alpha, x, incx, y, incy, ap) SSPR2 subroutine zhpr2 (uplo, n, alpha, x, incx, y, incy, ap) ZHPR2</p> <h2>Function Documentation</h2> <h3>subroutine chpr2 (character uplo, integer n, complex alpha, complex, dimension(*) x, integer incx, complex, dimension(*) y, integer incy, complex, dimension(*) ap)</h3>
<p><b>CHPR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPR2  performs the hermitian rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**H + conjg( alpha )*y*x**H + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an
!&gt; n by n hermitian matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the lower triangular part of the
!&gt;           updated matrix.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set, they are assumed to be zero, and on exit they
!&gt;           are set to zero.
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
!&gt; </pre> <h3>subroutine dspr2 (character uplo, integer n, double precision alpha, double precision, dimension(*) x, integer incx, double precision, dimension(*) y, integer incy, double precision, dimension(*) ap)</h3>
<p><b>DSPR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPR2  performs the symmetric rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**T + alpha*y*x**T + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an
!&gt; n by n symmetric matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the lower triangular part of the
!&gt;           updated matrix.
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
!&gt; </pre> <h3>subroutine sspr2 (character uplo, integer n, real alpha, real, dimension(*) x, integer incx, real, dimension(*) y, integer incy, real, dimension(*) ap)</h3>
<p><b>SSPR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPR2  performs the symmetric rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**T + alpha*y*x**T + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an
!&gt; n by n symmetric matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the lower triangular part of the
!&gt;           updated matrix.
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
!&gt; </pre> <h3>subroutine zhpr2 (character uplo, integer n, complex*16 alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(*) y, integer incy, complex*16, dimension(*) ap)</h3>
<p><b>ZHPR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPR2  performs the hermitian rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**H + conjg( alpha )*y*x**H + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an
!&gt; n by n hermitian matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the hermitian matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 2, 1 )
!&gt;           and a( 3, 1 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the lower triangular part of the
!&gt;           updated matrix.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set, they are assumed to be zero, and on exit they
!&gt;           are set to zero.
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
