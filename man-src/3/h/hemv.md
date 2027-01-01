---
title: "hemv(3)"
name: "hemv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hemv/"
description: "hemv – {he,sy}mv: Hermitian/symmetric matrix-vector multiply ([cz]symv in LAPACK)"
---

<p>hemv – {he,sy}mv: Hermitian/symmetric matrix-vector multiply ([cz]symv in LAPACK)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chemv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) CHEMV subroutine dsymv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) DSYMV subroutine ssymv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) SSYMV subroutine zhemv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) ZHEMV subroutine csymv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) CSYMV computes a matrix-vector product for a complex symmetric matrix. subroutine zsymv (uplo, n, alpha, a, lda, x, incx, beta, y, incy) ZSYMV computes a matrix-vector product for a complex symmetric matrix.</p> <h2>Function Documentation</h2> <h3>subroutine chemv (character uplo, integer n, complex alpha, complex, dimension(lda,*) a, integer lda, complex, dimension(*) x, integer incx, complex beta, complex, dimension(*) y, integer incy)</h3>
<p><b>CHEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine csymv (character uplo, integer n, complex alpha, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) x, integer incx, complex beta, complex, dimension( * ) y, integer incy)</h3>
<p><b>CSYMV</b> computes a matrix-vector product for a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry, with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry, with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, N ).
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

<p>NAG Ltd.</p> <h3>subroutine dsymv (character uplo, integer n, double precision alpha, double precision, dimension(lda,*) a, integer lda, double precision, dimension(*) x, integer incx, double precision beta, double precision, dimension(*) y, integer incy)</h3>
<p><b>DSYMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine ssymv (character uplo, integer n, real alpha, real, dimension(lda,*) a, integer lda, real, dimension(*) x, integer incx, real beta, real, dimension(*) y, integer incy)</h3>
<p><b>SSYMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine zhemv (character uplo, integer n, complex*16 alpha, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(*) x, integer incx, complex*16 beta, complex*16, dimension(*) y, integer incy)</h3>
<p><b>ZHEMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine zsymv (character uplo, integer n, complex*16 alpha, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) x, integer incx, complex*16 beta, complex*16, dimension( * ) y, integer incy)</h3>
<p><b>ZSYMV</b> computes a matrix-vector product for a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric matrix.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the array A is to be referenced as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   Only the upper triangular part of A
!&gt;                                  is to be referenced.
!&gt;
!&gt;              UPLO = 'L' or 'l'   Only the lower triangular part of A
!&gt;                                  is to be referenced.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry, with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced.
!&gt;           Before entry, with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, N ).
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
