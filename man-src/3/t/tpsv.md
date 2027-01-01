---
title: "tpsv(3)"
name: "tpsv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpsv/"
description: "tpsv – tpsv: triangular matrix-vector solve"
---

<p>tpsv – tpsv: triangular matrix-vector solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctpsv (uplo, trans, diag, n, ap, x, incx) CTPSV subroutine dtpsv (uplo, trans, diag, n, ap, x, incx) DTPSV subroutine stpsv (uplo, trans, diag, n, ap, x, incx) STPSV subroutine ztpsv (uplo, trans, diag, n, ap, x, incx) ZTPSV</p> <h2>Function Documentation</h2> <h3>subroutine ctpsv (character uplo, character trans, character diag, integer n, complex, dimension(*) ap, complex, dimension(*) x, integer incx)</h3>
<p><b>CTPSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTPSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 )
!&gt;           respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 )
!&gt;           respectively, and so on.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced, but are assumed to be unity.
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
!&gt; </pre> <h3>subroutine dtpsv (character uplo, character trans, character diag, integer n, double precision, dimension(*) ap, double precision, dimension(*) x, integer incx)</h3>
<p><b>DTPSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTPSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 )
!&gt;           respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 )
!&gt;           respectively, and so on.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced, but are assumed to be unity.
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
!&gt; </pre> <h3>subroutine stpsv (character uplo, character trans, character diag, integer n, real, dimension(*) ap, real, dimension(*) x, integer incx)</h3>
<p><b>STPSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STPSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 )
!&gt;           respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 )
!&gt;           respectively, and so on.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced, but are assumed to be unity.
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
!&gt; </pre> <h3>subroutine ztpsv (character uplo, character trans, character diag, integer n, complex*16, dimension(*) ap, complex*16, dimension(*) x, integer incx)</h3>
<p><b>ZTPSV</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTPSV  solves one of the systems of equations
!&gt;
!&gt;    A*x = b,   or   A**T*x = b,   or   A**H*x = b,
!&gt;
!&gt; where b and x are n element vectors and A is an n by n unit, or
!&gt; non-unit, upper or lower triangular matrix, supplied in packed form.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension at least
!&gt;           ( ( n*( n + 1 ) )/2 ).
!&gt;           Before entry with  UPLO = 'U' or 'u', the array AP must
!&gt;           contain the upper triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 1, 2 ) and a( 2, 2 )
!&gt;           respectively, and so on.
!&gt;           Before entry with UPLO = 'L' or 'l', the array AP must
!&gt;           contain the lower triangular matrix packed sequentially,
!&gt;           column by column, so that AP( 1 ) contains a( 1, 1 ),
!&gt;           AP( 2 ) and AP( 3 ) contain a( 2, 1 ) and a( 3, 1 )
!&gt;           respectively, and so on.
!&gt;           Note that when  DIAG = 'U' or 'u', the diagonal elements of
!&gt;           A are not referenced, but are assumed to be unity.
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
