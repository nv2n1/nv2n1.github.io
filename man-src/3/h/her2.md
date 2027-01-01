---
title: "her2(3)"
name: "her2"
section: "3"
letter: "h"
url: "/docs/linux/man/3-her2/"
description: "her2 – {he,sy}r2: Hermitian/symmetric rank-2 update"
---

<p>her2 – {he,sy}r2: Hermitian/symmetric rank-2 update</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cher2 (uplo, n, alpha, x, incx, y, incy, a, lda) CHER2 subroutine dsyr2 (uplo, n, alpha, x, incx, y, incy, a, lda) DSYR2 subroutine ssyr2 (uplo, n, alpha, x, incx, y, incy, a, lda) SSYR2 subroutine zher2 (uplo, n, alpha, x, incx, y, incy, a, lda) ZHER2</p> <h2>Function Documentation</h2> <h3>subroutine cher2 (character uplo, integer n, complex alpha, complex, dimension(*) x, integer incx, complex, dimension(*) y, integer incy, complex, dimension(lda,*) a, integer lda)</h3>
<p><b>CHER2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHER2  performs the hermitian rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**H + conjg( alpha )*y*x**H + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an n
!&gt; by n hermitian matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           upper triangular part of A is not referenced. On exit, the
!&gt;           lower triangular part of the array A is overwritten by the
!&gt;           lower triangular part of the updated matrix.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set, they are assumed to be zero, and on exit they
!&gt;           are set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine dsyr2 (character uplo, integer n, double precision alpha, double precision, dimension(*) x, integer incx, double precision, dimension(*) y, integer incy, double precision, dimension(lda,*) a, integer lda)</h3>
<p><b>DSYR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYR2  performs the symmetric rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**T + alpha*y*x**T + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an n
!&gt; by n symmetric matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced. On exit, the
!&gt;           lower triangular part of the array A is overwritten by the
!&gt;           lower triangular part of the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine ssyr2 (character uplo, integer n, real alpha, real, dimension(*) x, integer incx, real, dimension(*) y, integer incy, real, dimension(lda,*) a, integer lda)</h3>
<p><b>SSYR2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYR2  performs the symmetric rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**T + alpha*y*x**T + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an n
!&gt; by n symmetric matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           upper triangular part of A is not referenced. On exit, the
!&gt;           lower triangular part of the array A is overwritten by the
!&gt;           lower triangular part of the updated matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
!&gt; </pre> <h3>subroutine zher2 (character uplo, integer n, complex*16 alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(*) y, integer incy, complex*16, dimension(lda,*) a, integer lda)</h3>
<p><b>ZHER2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHER2  performs the hermitian rank 2 operation
!&gt;
!&gt;    A := alpha*x*y**H + conjg( alpha )*y*x**H + A,
!&gt;
!&gt; where alpha is a scalar, x and y are n element vectors and A is an n
!&gt; by n hermitian matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular part of the hermitian matrix and the strictly
!&gt;           upper triangular part of A is not referenced. On exit, the
!&gt;           lower triangular part of the array A is overwritten by the
!&gt;           lower triangular part of the updated matrix.
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set, they are assumed to be zero, and on exit they
!&gt;           are set to zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           max( 1, n ).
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
