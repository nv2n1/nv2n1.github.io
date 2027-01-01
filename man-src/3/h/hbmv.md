---
title: "hbmv(3)"
name: "hbmv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hbmv/"
description: "hbmv – {hb,sb}mv: Hermitian/symmetric matrix-vector multiply"
---

<p>hbmv – {hb,sb}mv: Hermitian/symmetric matrix-vector multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chbmv (uplo, n, k, alpha, a, lda, x, incx, beta, y, incy) CHBMV subroutine dsbmv (uplo, n, k, alpha, a, lda, x, incx, beta, y, incy) DSBMV subroutine ssbmv (uplo, n, k, alpha, a, lda, x, incx, beta, y, incy) SSBMV subroutine zhbmv (uplo, n, k, alpha, a, lda, x, incx, beta, y, incy) ZHBMV</p> <h2>Function Documentation</h2> <h3>subroutine chbmv (character uplo, integer n, integer k, complex alpha, complex, dimension(lda,*) a, integer lda, complex, dimension(*) x, integer incx, complex beta, complex, dimension(*) y, integer incy)</h3>
<p><b>CHBMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHBMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian band matrix, with k super-diagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the band matrix A is being supplied as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  being supplied.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  being supplied.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry, K specifies the number of super-diagonals of the
!&gt;           matrix A. K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the hermitian matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer the upper
!&gt;           triangular part of a hermitian band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = K + 1 - J
!&gt;                    DO 10, I = MAX( 1, J - K ), J
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Before entry with UPLO = 'L' or 'l', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the lower triangular
!&gt;           band part of the hermitian matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer the lower
!&gt;           triangular part of a hermitian band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           ( k + 1 ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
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
!&gt;           On entry, BETA specifies the scalar beta.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the
!&gt;           vector y. On exit, Y is overwritten by the updated vector y.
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
!&gt; </pre> <h3>subroutine dsbmv (character uplo, integer n, integer k, double precision alpha, double precision, dimension(lda,*) a, integer lda, double precision, dimension(*) x, integer incx, double precision beta, double precision, dimension(*) y, integer incy)</h3>
<p><b>DSBMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSBMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric band matrix, with k super-diagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the band matrix A is being supplied as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  being supplied.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  being supplied.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry, K specifies the number of super-diagonals of the
!&gt;           matrix A. K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION.
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the symmetric matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer the upper
!&gt;           triangular part of a symmetric band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = K + 1 - J
!&gt;                    DO 10, I = MAX( 1, J - K ), J
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Before entry with UPLO = 'L' or 'l', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the lower triangular
!&gt;           band part of the symmetric matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer the lower
!&gt;           triangular part of a symmetric band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           ( k + 1 ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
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
!&gt;           On entry, BETA specifies the scalar beta.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the
!&gt;           vector y. On exit, Y is overwritten by the updated vector y.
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
!&gt; </pre> <h3>subroutine ssbmv (character uplo, integer n, integer k, real alpha, real, dimension(lda,*) a, integer lda, real, dimension(*) x, integer incx, real beta, real, dimension(*) y, integer incy)</h3>
<p><b>SSBMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSBMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n symmetric band matrix, with k super-diagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the band matrix A is being supplied as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  being supplied.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  being supplied.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry, K specifies the number of super-diagonals of the
!&gt;           matrix A. K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the symmetric matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer the upper
!&gt;           triangular part of a symmetric band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = K + 1 - J
!&gt;                    DO 10, I = MAX( 1, J - K ), J
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Before entry with UPLO = 'L' or 'l', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the lower triangular
!&gt;           band part of the symmetric matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer the lower
!&gt;           triangular part of a symmetric band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           ( k + 1 ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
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
!&gt;           On entry, BETA specifies the scalar beta.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the
!&gt;           vector y. On exit, Y is overwritten by the updated vector y.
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
!&gt; </pre> <h3>subroutine zhbmv (character uplo, integer n, integer k, complex*16 alpha, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(*) x, integer incx, complex*16 beta, complex*16, dimension(*) y, integer incy)</h3>
<p><b>ZHBMV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHBMV  performs the matrix-vector  operation
!&gt;
!&gt;    y := alpha*A*x + beta*y,
!&gt;
!&gt; where alpha and beta are scalars, x and y are n element vectors and
!&gt; A is an n by n hermitian band matrix, with k super-diagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the upper or lower
!&gt;           triangular part of the band matrix A is being supplied as
!&gt;           follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   The upper triangular part of A is
!&gt;                                  being supplied.
!&gt;
!&gt;              UPLO = 'L' or 'l'   The lower triangular part of A is
!&gt;                                  being supplied.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry, K specifies the number of super-diagonals of the
!&gt;           matrix A. K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry, ALPHA specifies the scalar alpha.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the hermitian matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer the upper
!&gt;           triangular part of a hermitian band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = K + 1 - J
!&gt;                    DO 10, I = MAX( 1, J - K ), J
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Before entry with UPLO = 'L' or 'l', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the lower triangular
!&gt;           band part of the hermitian matrix, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer the lower
!&gt;           triangular part of a hermitian band matrix from conventional
!&gt;           full matrix storage to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that the imaginary parts of the diagonal elements need
!&gt;           not be set and are assumed to be zero.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;           On entry, LDA specifies the first dimension of A as declared
!&gt;           in the calling (sub) program. LDA must be at least
!&gt;           ( k + 1 ).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCX ) ).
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
!&gt;           On entry, BETA specifies the scalar beta.
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension at least
!&gt;           ( 1 + ( n - 1 )*abs( INCY ) ).
!&gt;           Before entry, the incremented array Y must contain the
!&gt;           vector y. On exit, Y is overwritten by the updated vector y.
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
