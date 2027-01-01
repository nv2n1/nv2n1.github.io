---
title: "hesvx(3)"
name: "hesvx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hesvx/"
description: "hesvx – {he,sy}svx: rook (v1, expert)"
---

<p>hesvx – {he,sy}svx: rook (v1, expert)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chesvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, rwork, info) CHESVX computes the solution to system of linear equations A * X = B for HE matrices subroutine csysvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, rwork, info) CSYSVX computes the solution to system of linear equations A * X = B for SY matrices subroutine dsysvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, iwork, info) DSYSVX computes the solution to system of linear equations A * X = B for SY matrices subroutine ssysvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, iwork, info) SSYSVX computes the solution to system of linear equations A * X = B for SY matrices subroutine zhesvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, rwork, info) ZHESVX computes the solution to system of linear equations A * X = B for HE matrices subroutine zsysvx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, lwork, rwork, info) ZSYSVX computes the solution to system of linear equations A * X = B for SY matrices</p> <h2>Function Documentation</h2> <h3>subroutine chesvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CHESVX computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHESVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a complex system of linear equations A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**H,  if UPLO = 'U', or
!&gt;       A = L * D * L**H,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is Hermitian and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form
!&gt;                  of A.  A, AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The Hermitian matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by CHETRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CHETRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CHETRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= max(1,2*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= max(1,2*N,N*NB), where
!&gt;          NB is the optimal blocksize for CHETRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csysvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, integer lwork, real, dimension( * ) rwork, integer info)</h3>
<p><b> CSYSVX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSYSVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a complex system of linear equations A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form
!&gt;                  of A.  A, AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by CSYTRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CSYTRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CSYTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= max(1,2*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= max(1,2*N,N*NB), where
!&gt;          NB is the optimal blocksize for CSYTRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsysvx (character fact, character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DSYSVX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYSVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a real system of linear equations A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of
!&gt;                  A.  AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by DSYTRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by DSYTRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by DSYTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= max(1,3*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= max(1,3*N,N*NB), where
!&gt;          NB is the optimal blocksize for DSYTRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssysvx (character fact, character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SSYSVX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYSVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a real system of linear equations A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of
!&gt;                  A.  AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by SSYTRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by SSYTRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by SSYTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= max(1,3*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= max(1,3*N,N*NB), where
!&gt;          NB is the optimal blocksize for SSYTRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhesvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZHESVX computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHESVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a complex system of linear equations A * X = B,
!&gt; where A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**H,  if UPLO = 'U', or
!&gt;       A = L * D * L**H,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is Hermitian and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form
!&gt;                  of A.  A, AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The Hermitian matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by ZHETRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZHETRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZHETRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= MAX(1,2*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= MAX(1,2*N,N*NB), where
!&gt;          NB is the optimal blocksize for ZHETRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsysvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, integer lwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZSYSVX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSYSVX uses the diagonal pivoting factorization to compute the
!&gt; solution to a complex system of linear equations A * X = B,
!&gt; where A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A.
!&gt;    The form of the factorization is
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt; 2. If some D(i,i)=0, so that D is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 3. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 4. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of A has been
!&gt;          supplied on entry.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form
!&gt;                  of A.  A, AF and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;          upper triangular part of A contains the upper triangular part
!&gt;          of the matrix A, and the strictly lower triangular part of A
!&gt;          is not referenced.  If UPLO = 'L', the leading N-by-N lower
!&gt;          triangular part of A contains the lower triangular part of
!&gt;          the matrix A, and the strictly upper triangular part of A is
!&gt;          not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by ZSYTRF.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZSYTRF.
!&gt;          If IPIV(k) &gt; 0, then rows and columns k and IPIV(k) were
!&gt;          interchanged and D(k,k) is a 1-by-1 diagonal block.
!&gt;          If UPLO = 'U' and IPIV(k) = IPIV(k-1) &lt; 0, then rows and
!&gt;          columns k-1 and -IPIV(k) were interchanged and D(k-1:k,k-1:k)
!&gt;          is a 2-by-2 diagonal block.  If UPLO = 'L' and IPIV(k) =
!&gt;          IPIV(k+1) &lt; 0, then rows and columns k+1 and -IPIV(k) were
!&gt;          interchanged and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZSYTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          The N-by-NRHS right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A.  If RCOND is less than the machine precision (in
!&gt;          particular, if RCOND = 0), the matrix is singular to working
!&gt;          precision.  This condition is indicated by a return code of
!&gt;          INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The estimated forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).  The estimate is as reliable as
!&gt;          the estimate for RCOND, and is almost always a slight
!&gt;          overestimate of the true error.
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The length of WORK.  LWORK &gt;= max(1,2*N), and for best
!&gt;          performance, when FACT = 'N', LWORK &gt;= max(1,2*N,N*NB), where
!&gt;          NB is the optimal blocksize for ZSYTRF.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
!&gt;                &lt;= N:  D(i,i) is exactly zero.  The factorization
!&gt;                       has been completed but the factor D is exactly
!&gt;                       singular, so the solution and error bounds could
!&gt;                       not be computed. RCOND = 0 is returned.
!&gt;                = N+1: D is nonsingular, but RCOND is less than machine
!&gt;                       precision, meaning that the matrix is singular
!&gt;                       to working precision.  Nevertheless, the
!&gt;                       solution and error bounds are computed because
!&gt;                       there are a number of situations where the
!&gt;                       computed solution can be more accurate than the
!&gt;                       value of RCOND would suggest.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
