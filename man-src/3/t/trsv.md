---
title: "trsv(3)"
name: "trsv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trsv/"
description: "trsv – trsv: triangular matrix-vector solve"
---

<p>trsv – trsv: triangular matrix-vector solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrsv (uplo, trans, diag, n, a, lda, x, incx) CTRSV subroutine dtrsv (uplo, trans, diag, n, a, lda, x, incx) DTRSV subroutine strsv (uplo, trans, diag, n, a, lda, x, incx) STRSV subroutine ztrsv (uplo, trans, diag, n, a, lda, x, incx) ZTRSV</p> <h2>Function Documentation</h2> <h3>subroutine ctrsv (character uplo, character trans, character diag, integer n, complex, dimension(lda,*) a, integer lda, complex, dimension(*) x, integer incx)</h3>
<p><b>CTRSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular matrix and the strictly lower triangular part of
!&gt;           A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular matrix and the strictly upper triangular part of
!&gt;           A is not referenced.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced either, but are assumed to be unity.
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
!&gt; </pre> <h3>subroutine dtrsv (character uplo, character trans, character diag, integer n, double precision, dimension(lda,*) a, integer lda, double precision, dimension(*) x, integer incx)</h3>
<p><b>DTRSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular matrix and the strictly lower triangular part of
!&gt;           A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular matrix and the strictly upper triangular part of
!&gt;           A is not referenced.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced either, but are assumed to be unity.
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
!&gt;           element right-hand side vector b. On exit, X is overwritten
!&gt;           with the solution vector x.
!&gt; </pre>
<p><i>INCX</i></p>

<pre>!&gt;          INCX is INTEGER
!&gt;           On entry, INCX specifies the increment for the elements of
!&gt;           X. INCX must not be zero.
!&gt;
!&gt;  Level 2 Blas routine.
!&gt;
!&gt;  -- Written on 22-October-1986.
!&gt;     Jack Dongarra, Argonne National Lab.
!&gt;     Jeremy Du Croz, Nag Central Office.
!&gt;     Sven Hammarling, Nag Central Office.
!&gt;     Richard Hanson, Sandia National Labs.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strsv (character uplo, character trans, character diag, integer n, real, dimension(lda,*) a, integer lda, real, dimension(*) x, integer incx)</h3>
<p><b>STRSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular matrix and the strictly lower triangular part of
!&gt;           A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular matrix and the strictly upper triangular part of
!&gt;           A is not referenced.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced either, but are assumed to be unity.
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
!&gt; </pre> <h3>subroutine ztrsv (character uplo, character trans, character diag, integer n, complex*16, dimension(lda,*) a, integer lda, complex*16, dimension(*) x, integer incx)</h3>
<p><b>ZTRSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix.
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
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;           Before entry with  UPLO = 'U' or 'u', the leading n by n
!&gt;           upper triangular part of the array A must contain the upper
!&gt;           triangular matrix and the strictly lower triangular part of
!&gt;           A is not referenced.
!&gt;           Before entry with UPLO = 'L' or 'l', the leading n by n
!&gt;           lower triangular part of the array A must contain the lower
!&gt;           triangular matrix and the strictly upper triangular part of
!&gt;           A is not referenced.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced either, but are assumed to be unity.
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
