---
title: "ptsvx(3)"
name: "ptsvx"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptsvx/"
description: "ptsvx – ptsvx: factor and solve, expert"
---

<p>ptsvx – ptsvx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cptsvx (fact, n, nrhs, d, e, df, ef, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CPTSVX computes the solution to system of linear equations A * X = B for PT matrices subroutine dptsvx (fact, n, nrhs, d, e, df, ef, b, ldb, x, ldx, rcond, ferr, berr, work, info) DPTSVX computes the solution to system of linear equations A * X = B for PT matrices subroutine sptsvx (fact, n, nrhs, d, e, df, ef, b, ldb, x, ldx, rcond, ferr, berr, work, info) SPTSVX computes the solution to system of linear equations A * X = B for PT matrices subroutine zptsvx (fact, n, nrhs, d, e, df, ef, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZPTSVX computes the solution to system of linear equations A * X = B for PT matrices</p> <h2>Function Documentation</h2> <h3>subroutine cptsvx (character fact, integer n, integer nrhs, real, dimension( * ) d, complex, dimension( * ) e, real, dimension( * ) df, complex, dimension( * ) ef, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CPTSVX computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTSVX uses the factorization A = L*D*L**H to compute the solution
!&gt; to a complex system of linear equations A*X = B, where A is an
!&gt; N-by-N Hermitian positive definite tridiagonal matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the matrix A is factored as A = L*D*L**H, where L
!&gt;    is a unit lower bidiagonal matrix and D is diagonal.  The
!&gt;    factorization can also be regarded as having the form
!&gt;    A = U**H*D*U.
!&gt;
!&gt; 2. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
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
!&gt;          Specifies whether or not the factored form of the matrix
!&gt;          A is supplied on entry.
!&gt;          = 'F':  On entry, DF and EF contain the factored form of A.
!&gt;                  D, E, DF, and EF will not be modified.
!&gt;          = 'N':  The matrix A will be copied to DF and EF and
!&gt;                  factored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is REAL array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**H factorization of A.
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**H factorization of A.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is COMPLEX array, dimension (N-1)
!&gt;          If FACT = 'F', then EF is an input argument and on entry
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**H factorization of A.
!&gt;          If FACT = 'N', then EF is an output argument and on exit
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**H factorization of A.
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
!&gt;          The reciprocal condition number of the matrix A.  If RCOND
!&gt;          is less than the machine precision (in particular, if
!&gt;          RCOND = 0), the matrix is singular to working precision.
!&gt;          This condition is indicated by a return code of INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in any
!&gt;          element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  the leading principal minor of order i of A
!&gt;                       is not positive, so the factorization could not
!&gt;                       be completed, and the solution has not been
!&gt;                       computed. RCOND = 0 is returned.
!&gt;                = N+1: U is nonsingular, but RCOND is less than machine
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

<p>NAG Ltd.</p> <h3>subroutine dptsvx (character fact, integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) df, double precision, dimension( * ) ef, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer info)</h3>
<p><b> DPTSVX computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTSVX uses the factorization A = L*D*L**T to compute the solution
!&gt; to a real system of linear equations A*X = B, where A is an N-by-N
!&gt; symmetric positive definite tridiagonal matrix and X and B are
!&gt; N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the matrix A is factored as A = L*D*L**T, where L
!&gt;    is a unit lower bidiagonal matrix and D is diagonal.  The
!&gt;    factorization can also be regarded as having the form
!&gt;    A = U**T*D*U.
!&gt;
!&gt; 2. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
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
!&gt;          = 'F':  On entry, DF and EF contain the factored form of A.
!&gt;                  D, E, DF, and EF will not be modified.
!&gt;          = 'N':  The matrix A will be copied to DF and EF and
!&gt;                  factored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is DOUBLE PRECISION array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**T factorization of A.
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**T factorization of A.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is DOUBLE PRECISION array, dimension (N-1)
!&gt;          If FACT = 'F', then EF is an input argument and on entry
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**T factorization of A.
!&gt;          If FACT = 'N', then EF is an output argument and on exit
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**T factorization of A.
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
!&gt;          If INFO = 0 of INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The reciprocal condition number of the matrix A.  If RCOND
!&gt;          is less than the machine precision (in particular, if
!&gt;          RCOND = 0), the matrix is singular to working precision.
!&gt;          This condition is indicated by a return code of INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in any
!&gt;          element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  the leading principal minor of order i of A
!&gt;                       is not positive, so the factorization could not
!&gt;                       be completed, and the solution has not been
!&gt;                       computed. RCOND = 0 is returned.
!&gt;                = N+1: U is nonsingular, but RCOND is less than machine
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

<p>NAG Ltd.</p> <h3>subroutine sptsvx (character fact, integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) df, real, dimension( * ) ef, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer info)</h3>
<p><b> SPTSVX computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTSVX uses the factorization A = L*D*L**T to compute the solution
!&gt; to a real system of linear equations A*X = B, where A is an N-by-N
!&gt; symmetric positive definite tridiagonal matrix and X and B are
!&gt; N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the matrix A is factored as A = L*D*L**T, where L
!&gt;    is a unit lower bidiagonal matrix and D is diagonal.  The
!&gt;    factorization can also be regarded as having the form
!&gt;    A = U**T*D*U.
!&gt;
!&gt; 2. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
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
!&gt;          = 'F':  On entry, DF and EF contain the factored form of A.
!&gt;                  D, E, DF, and EF will not be modified.
!&gt;          = 'N':  The matrix A will be copied to DF and EF and
!&gt;                  factored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is REAL array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**T factorization of A.
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**T factorization of A.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is REAL array, dimension (N-1)
!&gt;          If FACT = 'F', then EF is an input argument and on entry
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**T factorization of A.
!&gt;          If FACT = 'N', then EF is an output argument and on exit
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**T factorization of A.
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
!&gt;          If INFO = 0 of INFO = N+1, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The reciprocal condition number of the matrix A.  If RCOND
!&gt;          is less than the machine precision (in particular, if
!&gt;          RCOND = 0), the matrix is singular to working precision.
!&gt;          This condition is indicated by a return code of INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in any
!&gt;          element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  the leading principal minor of order i of A
!&gt;                       is not positive, so the factorization could not
!&gt;                       be completed, and the solution has not been
!&gt;                       computed. RCOND = 0 is returned.
!&gt;                = N+1: U is nonsingular, but RCOND is less than machine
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

<p>NAG Ltd.</p> <h3>subroutine zptsvx (character fact, integer n, integer nrhs, double precision, dimension( * ) d, complex*16, dimension( * ) e, double precision, dimension( * ) df, complex*16, dimension( * ) ef, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZPTSVX computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTSVX uses the factorization A = L*D*L**H to compute the solution
!&gt; to a complex system of linear equations A*X = B, where A is an
!&gt; N-by-N Hermitian positive definite tridiagonal matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the matrix A is factored as A = L*D*L**H, where L
!&gt;    is a unit lower bidiagonal matrix and D is diagonal.  The
!&gt;    factorization can also be regarded as having the form
!&gt;    A = U**H*D*U.
!&gt;
!&gt; 2. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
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
!&gt;          Specifies whether or not the factored form of the matrix
!&gt;          A is supplied on entry.
!&gt;          = 'F':  On entry, DF and EF contain the factored form of A.
!&gt;                  D, E, DF, and EF will not be modified.
!&gt;          = 'N':  The matrix A will be copied to DF and EF and
!&gt;                  factored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is DOUBLE PRECISION array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**H factorization of A.
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the diagonal matrix D
!&gt;          from the L*D*L**H factorization of A.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is COMPLEX*16 array, dimension (N-1)
!&gt;          If FACT = 'F', then EF is an input argument and on entry
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**H factorization of A.
!&gt;          If FACT = 'N', then EF is an output argument and on exit
!&gt;          contains the (n-1) subdiagonal elements of the unit
!&gt;          bidiagonal factor L from the L*D*L**H factorization of A.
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
!&gt;          The reciprocal condition number of the matrix A.  If RCOND
!&gt;          is less than the machine precision (in particular, if
!&gt;          RCOND = 0), the matrix is singular to working precision.
!&gt;          This condition is indicated by a return code of INFO &gt; 0.
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in any
!&gt;          element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  the leading principal minor of order i of A
!&gt;                       is not positive, so the factorization could not
!&gt;                       be completed, and the solution has not been
!&gt;                       computed. RCOND = 0 is returned.
!&gt;                = N+1: U is nonsingular, but RCOND is less than machine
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
