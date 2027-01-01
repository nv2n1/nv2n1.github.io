---
title: "her(3)"
name: "her"
section: "3"
letter: "h"
url: "/docs/linux/man/3-her/"
description: "her – {he,sy}r: Hermitian/symmetric rank-1 update"
---

<p>her – {he,sy}r: Hermitian/symmetric rank-1 update</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cher (uplo, n, alpha, x, incx, a, lda) CHER subroutine dsyr (uplo, n, alpha, x, incx, a, lda) DSYR subroutine ssyr (uplo, n, alpha, x, incx, a, lda) SSYR subroutine zher (uplo, n, alpha, x, incx, a, lda) ZHER subroutine csyr (uplo, n, alpha, x, incx, a, lda) CSYR performs the symmetric rank-1 update of a complex symmetric matrix. subroutine zsyr (uplo, n, alpha, x, incx, a, lda) ZSYR performs the symmetric rank-1 update of a complex symmetric matrix.</p> <h2>Function Documentation</h2> <h3>subroutine cher (character uplo, integer n, real alpha, complex, dimension(*) x, integer incx, complex, dimension(lda,*) a, integer lda)</h3>
<p><b>CHER</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHER   performs the hermitian rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
!&gt; n by n hermitian matrix.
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
!&gt; </pre> <h3>subroutine csyr (character uplo, integer n, complex alpha, complex, dimension( * ) x, integer incx, complex, dimension( lda, * ) a, integer lda)</h3>
<p><b>CSYR</b> performs the symmetric rank-1 update of a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYR   performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a complex scalar, x is an n element vector and A is an
!&gt; n by n symmetric matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry, with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry, with UPLO = 'L' or 'l', the leading n by n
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
!&gt;           max( 1, N ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsyr (character uplo, integer n, double precision alpha, double precision, dimension(*) x, integer incx, double precision, dimension(lda,*) a, integer lda)</h3>
<p><b>DSYR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYR   performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**T + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
!&gt; n by n symmetric matrix.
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
!&gt; </pre> <h3>subroutine ssyr (character uplo, integer n, real alpha, real, dimension(*) x, integer incx, real, dimension(lda,*) a, integer lda)</h3>
<p><b>SSYR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYR   performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**T + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
!&gt; n by n symmetric matrix.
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
!&gt; </pre> <h3>subroutine zher (character uplo, integer n, double precision alpha, complex*16, dimension(*) x, integer incx, complex*16, dimension(lda,*) a, integer lda)</h3>
<p><b>ZHER</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHER   performs the hermitian rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a real scalar, x is an n element vector and A is an
!&gt; n by n hermitian matrix.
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
!&gt; </pre> <h3>subroutine zsyr (character uplo, integer n, complex*16 alpha, complex*16, dimension( * ) x, integer incx, complex*16, dimension( lda, * ) a, integer lda)</h3>
<p><b>ZSYR</b> performs the symmetric rank-1 update of a complex symmetric matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYR   performs the symmetric rank 1 operation
!&gt;
!&gt;    A := alpha*x*x**H + A,
!&gt;
!&gt; where alpha is a complex scalar, x is an n element vector and A is an
!&gt; n by n symmetric matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry, with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular part of the symmetric matrix and the strictly
!&gt;           lower triangular part of A is not referenced. On exit, the
!&gt;           upper triangular part of the array A is overwritten by the
!&gt;           upper triangular part of the updated matrix.
!&gt;           Before entry, with UPLO = 'L' or 'l', the leading n by n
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
!&gt;           max( 1, N ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
