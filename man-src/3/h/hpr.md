---
title: "hpr(3)"
name: "hpr"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpr/"
description: "hpr – {hp,sp}r: Hermitian/symmetric rank-1 update"
---

<p>hpr – {hp,sp}r: Hermitian/symmetric rank-1 update</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpr (uplo, n, alpha, x, incx, ap) CHPR subroutine dspr (uplo, n, alpha, x, incx, ap) DSPR subroutine sspr (uplo, n, alpha, x, incx, ap) SSPR subroutine zhpr (uplo, n, alpha, x, incx, ap) ZHPR subroutine cspr (uplo, n, alpha, x, incx, ap) CSPR performs the symmetrical rank-1 update of a complex symmetric packed matrix. subroutine zspr (uplo, n, alpha, x, incx, ap) ZSPR performs the symmetrical rank-1 update of a complex symmetric packed matrix.</p> <h2>Function Documentation</h2> <h3>subroutine chpr (character uplo, integer n, real alpha, complex, dimension(*) x, integer incx, complex, dimension(*) ap)</h3>
<p><b>CHPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPR    performs the hermitian rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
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

<pre>!&gt;          ALPHA is REAL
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
!&gt; </pre> <h3>subroutine cspr (character uplo, integer n, complex alpha, complex, dimension( * ) x, integer incx, complex, dimension( * ) ap)</h3>
<p><b>CSPR</b> performs the symmetrical rank-1 update of a complex symmetric packed matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPR    performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a complex scalar, x is an n element vector and A is an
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension at least
!&gt;           ( ( N*( N + 1 ) )/2 ).
!&gt;           Before entry, with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry, with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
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

<p>NAG Ltd.</p> <h3>subroutine dspr (character uplo, integer n, double precision alpha, double precision, dimension(*) x, integer incx, double precision, dimension(*) ap)</h3>
<p><b>DSPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPR    performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**T + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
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
!&gt; </pre> <h3>subroutine sspr (character uplo, integer n, real alpha, real, dimension(*) x, integer incx, real, dimension(*) ap)</h3>
<p><b>SSPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPR    performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**T + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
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
!&gt; </pre> <h3>subroutine zhpr (character uplo, integer n, double precision alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(*) ap)</h3>
<p><b>ZHPR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPR    performs the hermitian rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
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

<pre>!&gt;          ALPHA is DOUBLE PRECISION.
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
!&gt; </pre> <h3>subroutine zspr (character uplo, integer n, complex*16 alpha, complex*16, dimension( * ) x, integer incx, complex*16, dimension( * ) ap)</h3>
<p><b>ZSPR</b> performs the symmetrical rank-1 update of a complex symmetric packed matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPR    performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a complex scalar, x is an n element vector and A is an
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension at least
!&gt;           ( ( N*( N + 1 ) )/2 ).
!&gt;           Before entry, with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular part of the symmetric matrix
!&gt;           packed sequentially, column by column, so that AP( 1 )
!&gt;           contains a( 1, 1 ), AP( 2 ) and AP( 3 ) contain a( 1, 2 )
!&gt;           and a( 2, 2 ) respectively, and so on. On exit, the array
!&gt;           AP is overwritten by the upper triangular part of the
!&gt;           updated matrix.
!&gt;           Before entry, with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular part of the symmetric matrix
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
