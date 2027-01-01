---
title: "latrs3(3)"
name: "latrs3"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latrs3/"
description: "latrs3 – latrs3: triangular solve with robust scaling, level 3"
---

<p>latrs3 – latrs3: triangular solve with robust scaling, level 3</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatrs3 (uplo, trans, diag, normin, n, nrhs, a, lda, x, ldx, scale, cnorm, work, lwork, info) CLATRS3 solves a triangular system of equations with the scale factors set to prevent overflow. subroutine dlatrs3 (uplo, trans, diag, normin, n, nrhs, a, lda, x, ldx, scale, cnorm, work, lwork, info) DLATRS3 solves a triangular system of equations with the scale factors set to prevent overflow. subroutine slatrs3 (uplo, trans, diag, normin, n, nrhs, a, lda, x, ldx, scale, cnorm, work, lwork, info) SLATRS3 solves a triangular system of equations with the scale factors set to prevent overflow. subroutine zlatrs3 (uplo, trans, diag, normin, n, nrhs, a, lda, x, ldx, scale, cnorm, work, lwork, info) ZLATRS3 solves a triangular system of equations with the scale factors set to prevent overflow.</p> <h2>Function Documentation</h2> <h3>subroutine clatrs3 (character uplo, character trans, character diag, character normin, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldx, * ) x, integer ldx, real, dimension( * ) scale, real, dimension( * ) cnorm, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CLATRS3</b> solves a triangular system of equations with the scale factors set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATRS3 solves one of the triangular systems
!&gt;
!&gt;    A * X = B * diag(scale),  A**T * X = B * diag(scale), or
!&gt;    A**H * X = B * diag(scale)
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, A**H denotes the
!&gt; conjugate transpose of A. X and B are n-by-nrhs matrices and scale
!&gt; is an nrhs-element vector of scaling factors. A scaling factor scale(j)
!&gt; is usually less than or equal to 1, chosen such that X(:,j) is less
!&gt; than the overflow threshold. If the matrix A is singular (A(j,j) = 0
!&gt; for some j), then a non-trivial solution to A*X = 0 is returned. If
!&gt; the system is so badly scaled that the solution cannot be represented
!&gt; as (1/scale(k))*X(:,k), then x(:,k) = 0 and scale(k) is returned.
!&gt;
!&gt; This is a BLAS-3 version of LATRS for solving several right
!&gt; hand sides simultaneously.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of columns of X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          On entry, the right hand side B of the triangular system.
!&gt;          On exit, X is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max (1,N).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (NRHS)
!&gt;          The scaling factor s(k) is for the triangular system
!&gt;          A * x(:,k) = s(k)*b(:,k)  or  A**T* x(:,k) = s(k)*b(:,k).
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled.
!&gt;          If A(j,j) = 0 is encountered, a non-trivial vector x(:,k)
!&gt;          that is an exact or approximate solution to A*x(:,k) = 0
!&gt;          is returned. If the system so badly scaled that solution
!&gt;          cannot be presented as x(:,k) * 1/s(k), then x(:,k) = 0
!&gt;          is returned.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is REAL array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal size of
!&gt;          WORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(N,NRHS) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX(1, 2*NBA * MAX(NBA, MIN(NRHS, 32)), where
!&gt;          NBA = (N + NB - 1)/NB and NB is the optimal block size.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>  <h3>subroutine dlatrs3 (character uplo, character trans, character diag, character normin, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) scale, double precision, dimension( * ) cnorm, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DLATRS3</b> solves a triangular system of equations with the scale factors set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRS3 solves one of the triangular systems
!&gt;
!&gt;    A * X = B * diag(scale)  or  A**T * X = B * diag(scale)
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A. X and B are
!&gt; n by nrhs matrices and scale is an nrhs element vector of scaling
!&gt; factors. A scaling factor scale(j) is usually less than or equal
!&gt; to 1, chosen such that X(:,j) is less than the overflow threshold.
!&gt; If the matrix A is singular (A(j,j) = 0 for some j), then
!&gt; a non-trivial solution to A*X = 0 is returned. If the system is
!&gt; so badly scaled that the solution cannot be represented as
!&gt; (1/scale(k))*X(:,k), then x(:,k) = 0 and scale(k) is returned.
!&gt;
!&gt; This is a BLAS-3 version of LATRS for solving several right
!&gt; hand sides simultaneously.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of columns of X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          On entry, the right hand side B of the triangular system.
!&gt;          On exit, X is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max (1,N).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The scaling factor s(k) is for the triangular system
!&gt;          A * x(:,k) = s(k)*b(:,k)  or  A**T* x(:,k) = s(k)*b(:,k).
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled.
!&gt;          If A(j,j) = 0 is encountered, a non-trivial vector x(:,k)
!&gt;          that is an exact or approximate solution to A*x(:,k) = 0
!&gt;          is returned. If the system so badly scaled that solution
!&gt;          cannot be presented as x(:,k) * 1/s(k), then x(:,k) = 0
!&gt;          is returned.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK)).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal size of
!&gt;          WORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(N,NRHS) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX(1, 2*NBA * MAX(NBA, MIN(NRHS, 32)), where
!&gt;          NBA = (N + NB - 1)/NB and NB is the optimal block size.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>  <h3>subroutine slatrs3 (character uplo, character trans, character diag, character normin, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldx, * ) x, integer ldx, real, dimension( * ) scale, real, dimension( * ) cnorm, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SLATRS3</b> solves a triangular system of equations with the scale factors set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATRS3 solves one of the triangular systems
!&gt;
!&gt;    A * X = B * diag(scale)  or  A**T * X = B * diag(scale)
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A. X and B are
!&gt; n by nrhs matrices and scale is an nrhs element vector of scaling
!&gt; factors. A scaling factor scale(j) is usually less than or equal
!&gt; to 1, chosen such that X(:,j) is less than the overflow threshold.
!&gt; If the matrix A is singular (A(j,j) = 0 for some j), then
!&gt; a non-trivial solution to A*X = 0 is returned. If the system is
!&gt; so badly scaled that the solution cannot be represented as
!&gt; (1/scale(k))*X(:,k), then x(:,k) = 0 and scale(k) is returned.
!&gt;
!&gt; This is a BLAS-3 version of LATRS for solving several right
!&gt; hand sides simultaneously.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of columns of X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          On entry, the right hand side B of the triangular system.
!&gt;          On exit, X is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max (1,N).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (NRHS)
!&gt;          The scaling factor s(k) is for the triangular system
!&gt;          A * x(:,k) = s(k)*b(:,k)  or  A**T* x(:,k) = s(k)*b(:,k).
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled.
!&gt;          If A(j,j) = 0 is encountered, a non-trivial vector x(:,k)
!&gt;          that is an exact or approximate solution to A*x(:,k) = 0
!&gt;          is returned. If the system so badly scaled that solution
!&gt;          cannot be presented as x(:,k) * 1/s(k), then x(:,k) = 0
!&gt;          is returned.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is REAL array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(N,NRHS) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX(1, 2*NBA * MAX(NBA, MIN(NRHS, 32)), where
!&gt;          NBA = (N + NB - 1)/NB and NB is the optimal block size.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>  <h3>subroutine zlatrs3 (character uplo, character trans, character diag, character normin, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) scale, double precision, dimension( * ) cnorm, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZLATRS3</b> solves a triangular system of equations with the scale factors set to prevent overflow.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATRS3 solves one of the triangular systems
!&gt;
!&gt;    A * X = B * diag(scale),  A**T * X = B * diag(scale), or
!&gt;    A**H * X = B * diag(scale)
!&gt;
!&gt; with scaling to prevent overflow.  Here A is an upper or lower
!&gt; triangular matrix, A**T denotes the transpose of A, A**H denotes the
!&gt; conjugate transpose of A. X and B are n-by-nrhs matrices and scale
!&gt; is an nrhs-element vector of scaling factors. A scaling factor scale(j)
!&gt; is usually less than or equal to 1, chosen such that X(:,j) is less
!&gt; than the overflow threshold. If the matrix A is singular (A(j,j) = 0
!&gt; for some j), then a non-trivial solution to A*X = 0 is returned. If
!&gt; the system is so badly scaled that the solution cannot be represented
!&gt; as (1/scale(k))*X(:,k), then x(:,k) = 0 and scale(k) is returned.
!&gt;
!&gt; This is a BLAS-3 version of LATRS for solving several right
!&gt; hand sides simultaneously.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the operation applied to A.
!&gt;          = 'N':  Solve A * x = s*b  (No transpose)
!&gt;          = 'T':  Solve A**T* x = s*b  (Transpose)
!&gt;          = 'C':  Solve A**T* x = s*b  (Conjugate transpose)
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>NORMIN</i></p>

<pre>!&gt;          NORMIN is CHARACTER*1
!&gt;          Specifies whether CNORM has been set or not.
!&gt;          = 'Y':  CNORM contains the column norms on entry
!&gt;          = 'N':  CNORM is not set on entry.  On exit, the norms will
!&gt;                  be computed and stored in CNORM.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of columns of X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The triangular matrix A.  If UPLO = 'U', the leading n by n
!&gt;          upper triangular part of the array A contains the upper
!&gt;          triangular matrix, and the strictly lower triangular part of
!&gt;          A is not referenced.  If UPLO = 'L', the leading n by n lower
!&gt;          triangular part of the array A contains the lower triangular
!&gt;          matrix, and the strictly upper triangular part of A is not
!&gt;          referenced.  If DIAG = 'U', the diagonal elements of A are
!&gt;          also not referenced and are assumed to be 1.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max (1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          On entry, the right hand side B of the triangular system.
!&gt;          On exit, X is overwritten by the solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max (1,N).
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The scaling factor s(k) is for the triangular system
!&gt;          A * x(:,k) = s(k)*b(:,k)  or  A**T* x(:,k) = s(k)*b(:,k).
!&gt;          If SCALE = 0, the matrix A is singular or badly scaled.
!&gt;          If A(j,j) = 0 is encountered, a non-trivial vector x(:,k)
!&gt;          that is an exact or approximate solution to A*x(:,k) = 0
!&gt;          is returned. If the system so badly scaled that solution
!&gt;          cannot be presented as x(:,k) * 1/s(k), then x(:,k) = 0
!&gt;          is returned.
!&gt; </pre>
<p><i>CNORM</i></p>

<pre>!&gt;          CNORM is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          If NORMIN = 'Y', CNORM is an input argument and CNORM(j)
!&gt;          contains the norm of the off-diagonal part of the j-th column
!&gt;          of A.  If TRANS = 'N', CNORM(j) must be greater than or equal
!&gt;          to the infinity-norm, and if TRANS = 'T' or 'C', CNORM(j)
!&gt;          must be greater than or equal to the 1-norm.
!&gt;
!&gt;          If NORMIN = 'N', CNORM is an output argument and CNORM(j)
!&gt;          returns the 1-norm of the offdiagonal part of the j-th column
!&gt;          of A.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LWORK).
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal size of
!&gt;          WORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;
!&gt;          If MIN(N,NRHS) = 0, LWORK &gt;= 1, else
!&gt;          LWORK &gt;= MAX(1, 2*NBA * MAX(NBA, MIN(NRHS, 32)), where
!&gt;          NBA = (N + NB - 1)/NB and NB is the optimal block size.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal dimensions of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>  <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
