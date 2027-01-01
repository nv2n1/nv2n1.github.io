---
title: "tbsv(3)"
name: "tbsv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tbsv/"
description: "tbsv – tbsv: triangular matrix-vector solve"
---

<p>tbsv – tbsv: triangular matrix-vector solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctbsv (uplo, trans, diag, n, k, a, lda, x, incx) CTBSV subroutine dtbsv (uplo, trans, diag, n, k, a, lda, x, incx) DTBSV subroutine stbsv (uplo, trans, diag, n, k, a, lda, x, incx) STBSV subroutine ztbsv (uplo, trans, diag, n, k, a, lda, x, incx) ZTBSV</p> <h2>Function Documentation</h2> <h3>subroutine ctbsv (character uplo, character trans, character diag, integer n, integer k, complex, dimension(lda,*) a, integer lda, complex, dimension(*) x, integer incx)</h3>
<p><b>CTBSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTBSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular band matrix, with ( k + 1 )
!&gt; diagonals.
!&gt;
!&gt; No test for singularity or near-singularity is included in this
!&gt; routine. Such tests must be performed before calling this routine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the matrix is an upper or
!&gt;           lower triangular matrix as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   A is an upper triangular matrix.
!&gt;
!&gt;              UPLO = 'L' or 'l'   A is a lower triangular matrix.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the equations to be solved as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   A*x = b.
!&gt;
!&gt;              TRANS = 'T' or 't'   A**T*x = b.
!&gt;
!&gt;              TRANS = 'C' or 'c'   A**H*x = b.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with UPLO = 'U' or 'u', K specifies the number of
!&gt;           super-diagonals of the matrix A.
!&gt;           On entry with UPLO = 'L' or 'l', K specifies the number of
!&gt;           sub-diagonals of the matrix A.
!&gt;           K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer an upper
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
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
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer a lower
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that when DIAG = 'U' or 'u' the elements of the array A
!&gt;           corresponding to the diagonal elements of the matrix are not
!&gt;           referenced, but are assumed to be unity.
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
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element right-hand side vector b. On exit, X is overwritten
!&gt;           with the solution vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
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
!&gt; </pre> <h3>subroutine dtbsv (character uplo, character trans, character diag, integer n, integer k, double precision, dimension(lda,*) a, integer lda, double precision, dimension(*) x, integer incx)</h3>
<p><b>DTBSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTBSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular band matrix, with ( k + 1 )
!&gt; diagonals.
!&gt;
!&gt; No test for singularity or near-singularity is included in this
!&gt; routine. Such tests must be performed before calling this routine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the matrix is an upper or
!&gt;           lower triangular matrix as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   A is an upper triangular matrix.
!&gt;
!&gt;              UPLO = 'L' or 'l'   A is a lower triangular matrix.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the equations to be solved as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   A*x = b.
!&gt;
!&gt;              TRANS = 'T' or 't'   A**T*x = b.
!&gt;
!&gt;              TRANS = 'C' or 'c'   A**T*x = b.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with UPLO = 'U' or 'u', K specifies the number of
!&gt;           super-diagonals of the matrix A.
!&gt;           On entry with UPLO = 'L' or 'l', K specifies the number of
!&gt;           sub-diagonals of the matrix A.
!&gt;           K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer an upper
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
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
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer a lower
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that when DIAG = 'U' or 'u' the elements of the array A
!&gt;           corresponding to the diagonal elements of the matrix are not
!&gt;           referenced, but are assumed to be unity.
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
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element right-hand side vector b. On exit, X is overwritten
!&gt;           with the solution vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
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
!&gt; </pre> <h3>subroutine stbsv (character uplo, character trans, character diag, integer n, integer k, real, dimension(lda,*) a, integer lda, real, dimension(*) x, integer incx)</h3>
<p><b>STBSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STBSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular band matrix, with ( k + 1 )
!&gt; diagonals.
!&gt;
!&gt; No test for singularity or near-singularity is included in this
!&gt; routine. Such tests must be performed before calling this routine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the matrix is an upper or
!&gt;           lower triangular matrix as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   A is an upper triangular matrix.
!&gt;
!&gt;              UPLO = 'L' or 'l'   A is a lower triangular matrix.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the equations to be solved as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   A*x = b.
!&gt;
!&gt;              TRANS = 'T' or 't'   A**T*x = b.
!&gt;
!&gt;              TRANS = 'C' or 'c'   A**T*x = b.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with UPLO = 'U' or 'u', K specifies the number of
!&gt;           super-diagonals of the matrix A.
!&gt;           On entry with UPLO = 'L' or 'l', K specifies the number of
!&gt;           sub-diagonals of the matrix A.
!&gt;           K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer an upper
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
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
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer a lower
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that when DIAG = 'U' or 'u' the elements of the array A
!&gt;           corresponding to the diagonal elements of the matrix are not
!&gt;           referenced, but are assumed to be unity.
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
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element right-hand side vector b. On exit, X is overwritten
!&gt;           with the solution vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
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
!&gt; </pre> <h3>subroutine ztbsv (character uplo, character trans, character diag, integer n, integer k, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(*) x, integer incx)</h3>
<p><b>ZTBSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTBSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular band matrix, with ( k + 1 )
!&gt; diagonals.
!&gt;
!&gt; No test for singularity or near-singularity is included in this
!&gt; routine. Such tests must be performed before calling this routine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the matrix is an upper or
!&gt;           lower triangular matrix as follows:
!&gt;
!&gt;              UPLO = 'U' or 'u'   A is an upper triangular matrix.
!&gt;
!&gt;              UPLO = 'L' or 'l'   A is a lower triangular matrix.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS specifies the equations to be solved as
!&gt;           follows:
!&gt;
!&gt;              TRANS = 'N' or 'n'   A*x = b.
!&gt;
!&gt;              TRANS = 'T' or 't'   A**T*x = b.
!&gt;
!&gt;              TRANS = 'C' or 'c'   A**H*x = b.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the order of the matrix A.
!&gt;           N must be at least zero.
!&gt; </pre>
<p><i>K</i></p>

<pre>!&gt;          K is INTEGER
!&gt;           On entry with UPLO = 'U' or 'u', K specifies the number of
!&gt;           super-diagonals of the matrix A.
!&gt;           On entry with UPLO = 'L' or 'l', K specifies the number of
!&gt;           sub-diagonals of the matrix A.
!&gt;           K must satisfy  0 .le. K.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry with UPLO = 'U' or 'u', the leading ( k + 1 )
!&gt;           by n part of the array A must contain the upper triangular
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row
!&gt;           ( k + 1 ) of the array, the first super-diagonal starting at
!&gt;           position 2 in row k, and so on. The top left k by k triangle
!&gt;           of the array A is not referenced.
!&gt;           The following program segment will transfer an upper
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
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
!&gt;           band part of the matrix of coefficients, supplied column by
!&gt;           column, with the leading diagonal of the matrix in row 1 of
!&gt;           the array, the first sub-diagonal starting at position 1 in
!&gt;           row 2, and so on. The bottom right k by k triangle of the
!&gt;           array A is not referenced.
!&gt;           The following program segment will transfer a lower
!&gt;           triangular band matrix from conventional full matrix storage
!&gt;           to band storage:
!&gt;
!&gt;                 DO 20, J = 1, N
!&gt;                    M = 1 - J
!&gt;                    DO 10, I = J, MIN( N, J + K )
!&gt;                       A( M + I, J ) = matrix( I, J )
!&gt;              10    CONTINUE
!&gt;              20 CONTINUE
!&gt;
!&gt;           Note that when DIAG = 'U' or 'u' the elements of the array A
!&gt;           corresponding to the diagonal elements of the matrix are not
!&gt;           referenced, but are assumed to be unity.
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
!&gt;           Before entry, the incremented array X must contain the n
!&gt;           element right-hand side vector b. On exit, X is overwritten
!&gt;           with the solution vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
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
