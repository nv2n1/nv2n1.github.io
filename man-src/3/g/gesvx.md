---
title: "gesvx(3)"
name: "gesvx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesvx/"
description: "gesvx – gesvx: factor and solve, expert"
---

<p>gesvx – gesvx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgesvx (fact, trans, n, nrhs, a, lda, af, ldaf, ipiv, equed, r, c, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CGESVX computes the solution to system of linear equations A * X = B for GE matrices subroutine dgesvx (fact, trans, n, nrhs, a, lda, af, ldaf, ipiv, equed, r, c, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) DGESVX computes the solution to system of linear equations A * X = B for GE matrices subroutine sgesvx (fact, trans, n, nrhs, a, lda, af, ldaf, ipiv, equed, r, c, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) SGESVX computes the solution to system of linear equations A * X = B for GE matrices subroutine zgesvx (fact, trans, n, nrhs, a, lda, af, ldaf, ipiv, equed, r, c, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZGESVX computes the solution to system of linear equations A * X = B for GE matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgesvx (character fact, character trans, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, real, dimension( * ) r, real, dimension( * ) c, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGESVX computes the solution to system of linear equations A * X = B for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESVX uses the LU factorization to compute the solution to a complex
!&gt; system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;       TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;       TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the LU decomposition is used to factor the
!&gt;    matrix A (after equilibration if FACT = 'E') as
!&gt;       A = P * L * U,
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt; 3. If some U(i,i)=0, so that U is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;                  If EQUED is not 'N', the matrix A has been
!&gt;                  equilibrated with scaling factors given by R and C.
!&gt;                  A, AF, and IPIV are not modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
!&gt;          On entry, the N-by-N matrix A.  If FACT = 'F' and EQUED is
!&gt;          not 'N', then A must have been equilibrated by the scaling
!&gt;          factors in R and/or C.  A is not modified if FACT = 'F' or
!&gt;          'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;          EQUED = 'R':  A := diag(R) * A
!&gt;          EQUED = 'C':  A := A * diag(C)
!&gt;          EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the factors L and U from the factorization
!&gt;          A = P*L*U as computed by CGETRF.  If EQUED .ne. 'N', then
!&gt;          AF is the factored form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A (see the description of A for
!&gt;          the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          as computed by CGETRF; row i of the matrix was interchanged
!&gt;          with row IPIV(i).
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (N)
!&gt;          The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;          multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;          is not accessed.  R is an input argument if FACT = 'F';
!&gt;          otherwise, R is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'R' or 'B', each element of R must be positive.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;          multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;          is not accessed.  C is an input argument if FACT = 'F';
!&gt;          otherwise, C is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'C' or 'B', each element of C must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit,
!&gt;          if EQUED = 'N', B is not modified;
!&gt;          if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;          diag(R)*B;
!&gt;          if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;          overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X
!&gt;          to the original system of equations.  Note that A and B are
!&gt;          modified on exit if EQUED .ne. 'N', and the solution to the
!&gt;          equilibrated system is inv(diag(C))*X if TRANS = 'N' and
!&gt;          EQUED = 'C' or 'B', or inv(diag(R))*X if TRANS = 'T' or 'C'
!&gt;          and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A after equilibration (if done).  If RCOND is less than the
!&gt;          machine precision (in particular, if RCOND = 0), the matrix
!&gt;          is singular to working precision.  This condition is
!&gt;          indicated by a return code of INFO &gt; 0.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (MAX(1,2*N))
!&gt;          On exit, RWORK(1) contains the reciprocal pivot growth
!&gt;          factor norm(A)/norm(U). The  norm is
!&gt;          used. If RWORK(1) is much less than 1, then the stability
!&gt;          of the LU factorization of the (equilibrated) matrix A
!&gt;          could be poor. This also means that the solution X, condition
!&gt;          estimator RCOND, and forward error bound FERR could be
!&gt;          unreliable. If factorization fails with 0&lt;INFO&lt;=N, then
!&gt;          RWORK(1) contains the reciprocal pivot growth factor for the
!&gt;          leading INFO columns of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization has
!&gt;                       been completed, but the factor U is exactly
!&gt;                       singular, so the solution and error bounds
!&gt;                       could not be computed. RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine dgesvx (character fact, character trans, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGESVX computes the solution to system of linear equations A * X = B for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESVX uses the LU factorization to compute the solution to a real
!&gt; system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;       TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;       TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the LU decomposition is used to factor the
!&gt;    matrix A (after equilibration if FACT = 'E') as
!&gt;       A = P * L * U,
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt; 3. If some U(i,i)=0, so that U is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;                  If EQUED is not 'N', the matrix A has been
!&gt;                  equilibrated with scaling factors given by R and C.
!&gt;                  A, AF, and IPIV are not modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Transpose)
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
!&gt;          On entry, the N-by-N matrix A.  If FACT = 'F' and EQUED is
!&gt;          not 'N', then A must have been equilibrated by the scaling
!&gt;          factors in R and/or C.  A is not modified if FACT = 'F' or
!&gt;          'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;          EQUED = 'R':  A := diag(R) * A
!&gt;          EQUED = 'C':  A := A * diag(C)
!&gt;          EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the factors L and U from the factorization
!&gt;          A = P*L*U as computed by DGETRF.  If EQUED .ne. 'N', then
!&gt;          AF is the factored form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A (see the description of A for
!&gt;          the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          as computed by DGETRF; row i of the matrix was interchanged
!&gt;          with row IPIV(i).
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (N)
!&gt;          The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;          multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;          is not accessed.  R is an input argument if FACT = 'F';
!&gt;          otherwise, R is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'R' or 'B', each element of R must be positive.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;          multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;          is not accessed.  C is an input argument if FACT = 'F';
!&gt;          otherwise, C is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'C' or 'B', each element of C must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit,
!&gt;          if EQUED = 'N', B is not modified;
!&gt;          if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;          diag(R)*B;
!&gt;          if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;          overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X
!&gt;          to the original system of equations.  Note that A and B are
!&gt;          modified on exit if EQUED .ne. 'N', and the solution to the
!&gt;          equilibrated system is inv(diag(C))*X if TRANS = 'N' and
!&gt;          EQUED = 'C' or 'B', or inv(diag(R))*X if TRANS = 'T' or 'C'
!&gt;          and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A after equilibration (if done).  If RCOND is less than the
!&gt;          machine precision (in particular, if RCOND = 0), the matrix
!&gt;          is singular to working precision.  This condition is
!&gt;          indicated by a return code of INFO &gt; 0.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,4*N))
!&gt;          On exit, WORK(1) contains the reciprocal pivot growth
!&gt;          factor norm(A)/norm(U). The  norm is
!&gt;          used. If WORK(1) is much less than 1, then the stability
!&gt;          of the LU factorization of the (equilibrated) matrix A
!&gt;          could be poor. This also means that the solution X, condition
!&gt;          estimator RCOND, and forward error bound FERR could be
!&gt;          unreliable. If factorization fails with 0&lt;INFO&lt;=N, then
!&gt;          WORK(1) contains the reciprocal pivot growth factor for the
!&gt;          leading INFO columns of A.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization has
!&gt;                       been completed, but the factor U is exactly
!&gt;                       singular, so the solution and error bounds
!&gt;                       could not be computed. RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine sgesvx (character fact, character trans, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, real, dimension( * ) r, real, dimension( * ) c, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGESVX computes the solution to system of linear equations A * X = B for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESVX uses the LU factorization to compute the solution to a real
!&gt; system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;       TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;       TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the LU decomposition is used to factor the
!&gt;    matrix A (after equilibration if FACT = 'E') as
!&gt;       A = P * L * U,
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt; 3. If some U(i,i)=0, so that U is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;                  If EQUED is not 'N', the matrix A has been
!&gt;                  equilibrated with scaling factors given by R and C.
!&gt;                  A, AF, and IPIV are not modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Transpose)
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
!&gt;          On entry, the N-by-N matrix A.  If FACT = 'F' and EQUED is
!&gt;          not 'N', then A must have been equilibrated by the scaling
!&gt;          factors in R and/or C.  A is not modified if FACT = 'F' or
!&gt;          'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;          EQUED = 'R':  A := diag(R) * A
!&gt;          EQUED = 'C':  A := A * diag(C)
!&gt;          EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the factors L and U from the factorization
!&gt;          A = P*L*U as computed by SGETRF.  If EQUED .ne. 'N', then
!&gt;          AF is the factored form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A (see the description of A for
!&gt;          the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          as computed by SGETRF; row i of the matrix was interchanged
!&gt;          with row IPIV(i).
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (N)
!&gt;          The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;          multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;          is not accessed.  R is an input argument if FACT = 'F';
!&gt;          otherwise, R is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'R' or 'B', each element of R must be positive.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;          The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;          multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;          is not accessed.  C is an input argument if FACT = 'F';
!&gt;          otherwise, C is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'C' or 'B', each element of C must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit,
!&gt;          if EQUED = 'N', B is not modified;
!&gt;          if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;          diag(R)*B;
!&gt;          if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;          overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X
!&gt;          to the original system of equations.  Note that A and B are
!&gt;          modified on exit if EQUED .ne. 'N', and the solution to the
!&gt;          equilibrated system is inv(diag(C))*X if TRANS = 'N' and
!&gt;          EQUED = 'C' or 'B', or inv(diag(R))*X if TRANS = 'T' or 'C'
!&gt;          and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A after equilibration (if done).  If RCOND is less than the
!&gt;          machine precision (in particular, if RCOND = 0), the matrix
!&gt;          is singular to working precision.  This condition is
!&gt;          indicated by a return code of INFO &gt; 0.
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

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,4*N))
!&gt;          On exit, WORK(1) contains the reciprocal pivot growth
!&gt;          factor norm(A)/norm(U). The  norm is
!&gt;          used. If WORK(1) is much less than 1, then the stability
!&gt;          of the LU factorization of the (equilibrated) matrix A
!&gt;          could be poor. This also means that the solution X, condition
!&gt;          estimator RCOND, and forward error bound FERR could be
!&gt;          unreliable. If factorization fails with 0&lt;INFO&lt;=N, then
!&gt;          WORK(1) contains the reciprocal pivot growth factor for the
!&gt;          leading INFO columns of A.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization has
!&gt;                       been completed, but the factor U is exactly
!&gt;                       singular, so the solution and error bounds
!&gt;                       could not be computed. RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine zgesvx (character fact, character trans, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) r, double precision, dimension( * ) c, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGESVX computes the solution to system of linear equations A * X = B for GE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESVX uses the LU factorization to compute the solution to a complex
!&gt; system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;       TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;       TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the LU decomposition is used to factor the
!&gt;    matrix A (after equilibration if FACT = 'E') as
!&gt;       A = P * L * U,
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt; 3. If some U(i,i)=0, so that U is exactly singular, then the routine
!&gt;    returns with INFO = i. Otherwise, the factored form of A is used
!&gt;    to estimate the condition number of the matrix A.  If the
!&gt;    reciprocal of the condition number is less than machine precision,
!&gt;    INFO = N+1 is returned as a warning, but the routine still goes on
!&gt;    to solve for X and compute error bounds as described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;                  If EQUED is not 'N', the matrix A has been
!&gt;                  equilibrated with scaling factors given by R and C.
!&gt;                  A, AF, and IPIV are not modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose)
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
!&gt;          On entry, the N-by-N matrix A.  If FACT = 'F' and EQUED is
!&gt;          not 'N', then A must have been equilibrated by the scaling
!&gt;          factors in R and/or C.  A is not modified if FACT = 'F' or
!&gt;          'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;          EQUED = 'R':  A := diag(R) * A
!&gt;          EQUED = 'C':  A := A * diag(C)
!&gt;          EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the factors L and U from the factorization
!&gt;          A = P*L*U as computed by ZGETRF.  If EQUED .ne. 'N', then
!&gt;          AF is the factored form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the factors L and U from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A (see the description of A for
!&gt;          the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          as computed by ZGETRF; row i of the matrix was interchanged
!&gt;          with row IPIV(i).
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the original matrix A.
!&gt;
!&gt;          If FACT = 'E', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the factorization A = P*L*U
!&gt;          of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;                  diag(R).
!&gt;          = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;                  by diag(C).
!&gt;          = 'B':  Both row and column equilibration, i.e., A has been
!&gt;                  replaced by diag(R) * A * diag(C).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (N)
!&gt;          The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;          multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;          is not accessed.  R is an input argument if FACT = 'F';
!&gt;          otherwise, R is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'R' or 'B', each element of R must be positive.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;          The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;          multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;          is not accessed.  C is an input argument if FACT = 'F';
!&gt;          otherwise, C is an output argument.  If FACT = 'F' and
!&gt;          EQUED = 'C' or 'B', each element of C must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit,
!&gt;          if EQUED = 'N', B is not modified;
!&gt;          if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;          diag(R)*B;
!&gt;          if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;          overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X
!&gt;          to the original system of equations.  Note that A and B are
!&gt;          modified on exit if EQUED .ne. 'N', and the solution to the
!&gt;          equilibrated system is inv(diag(C))*X if TRANS = 'N' and
!&gt;          EQUED = 'C' or 'B', or inv(diag(R))*X if TRANS = 'T' or 'C'
!&gt;          and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;          The estimate of the reciprocal condition number of the matrix
!&gt;          A after equilibration (if done).  If RCOND is less than the
!&gt;          machine precision (in particular, if RCOND = 0), the matrix
!&gt;          is singular to working precision.  This condition is
!&gt;          indicated by a return code of INFO &gt; 0.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (MAX(1,2*N))
!&gt;          On exit, RWORK(1) contains the reciprocal pivot growth
!&gt;          factor norm(A)/norm(U). The  norm is
!&gt;          used. If RWORK(1) is much less than 1, then the stability
!&gt;          of the LU factorization of the (equilibrated) matrix A
!&gt;          could be poor. This also means that the solution X, condition
!&gt;          estimator RCOND, and forward error bound FERR could be
!&gt;          unreliable. If factorization fails with 0&lt;INFO&lt;=N, then
!&gt;          RWORK(1) contains the reciprocal pivot growth factor for the
!&gt;          leading INFO columns of A.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization has
!&gt;                       been completed, but the factor U is exactly
!&gt;                       singular, so the solution and error bounds
!&gt;                       could not be computed. RCOND = 0 is returned.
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
