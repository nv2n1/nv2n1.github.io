---
title: "posvx(3)"
name: "posvx"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posvx/"
description: "posvx – posvx: factor and solve, expert"
---

<p>posvx – posvx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cposvx (fact, uplo, n, nrhs, a, lda, af, ldaf, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CPOSVX computes the solution to system of linear equations A * X = B for PO matrices subroutine dposvx (fact, uplo, n, nrhs, a, lda, af, ldaf, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) DPOSVX computes the solution to system of linear equations A * X = B for PO matrices subroutine sposvx (fact, uplo, n, nrhs, a, lda, af, ldaf, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) SPOSVX computes the solution to system of linear equations A * X = B for PO matrices subroutine zposvx (fact, uplo, n, nrhs, a, lda, af, ldaf, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZPOSVX computes the solution to system of linear equations A * X = B for PO matrices</p> <h2>Function Documentation</h2> <h3>subroutine cposvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, character equed, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CPOSVX computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOSVX uses the Cholesky factorization A = U**H*U or A = L*L**H to
!&gt; compute the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       diag(S) * A * diag(S) * inv(diag(S)) * X = diag(S) * B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the Cholesky decomposition is used to
!&gt;    factor the matrix A (after equilibration if FACT = 'E') as
!&gt;       A = U**H* U,  if UPLO = 'U', or
!&gt;       A = L * L**H,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix and L is a lower triangular
!&gt;    matrix.
!&gt;
!&gt; 3. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(S) so that it solves the original system before
!&gt;    equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  A and AF will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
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
!&gt;          On entry, the Hermitian matrix A, except if FACT = 'F' and
!&gt;          EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AF is the factored form
!&gt;          of the equilibrated matrix diag(S)*A*diag(S).
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H of the equilibrated
!&gt;          matrix A (see the description of A for the form of the
!&gt;          equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A; not accessed if EQUED = 'N'.  S is
!&gt;          an input argument if FACT = 'F'; otherwise, S is an output
!&gt;          argument.  If FACT = 'F' and EQUED = 'Y', each element of S
!&gt;          must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS righthand side matrix B.
!&gt;          On exit, if EQUED = 'N', B is not modified; if EQUED = 'Y',
!&gt;          B is overwritten by diag(S) * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X to
!&gt;          the original system of equations.  Note that if EQUED = 'Y',
!&gt;          A and B are modified on exit, and the solution to the
!&gt;          equilibrated system is inv(diag(S))*X.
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

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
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

<p>NAG Ltd.</p> <h3>subroutine dposvx (character fact, character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, character equed, double precision, dimension( * ) s, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DPOSVX computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOSVX uses the Cholesky factorization A = U**T*U or A = L*L**T to
!&gt; compute the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       diag(S) * A * diag(S) * inv(diag(S)) * X = diag(S) * B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the Cholesky decomposition is used to
!&gt;    factor the matrix A (after equilibration if FACT = 'E') as
!&gt;       A = U**T* U,  if UPLO = 'U', or
!&gt;       A = L * L**T,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix and L is a lower triangular
!&gt;    matrix.
!&gt;
!&gt; 3. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(S) so that it solves the original system before
!&gt;    equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  A and AF will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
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
!&gt;          On entry, the symmetric matrix A, except if FACT = 'F' and
!&gt;          EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AF is the factored form
!&gt;          of the equilibrated matrix diag(S)*A*diag(S).
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T of the equilibrated
!&gt;          matrix A (see the description of A for the form of the
!&gt;          equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A; not accessed if EQUED = 'N'.  S is
!&gt;          an input argument if FACT = 'F'; otherwise, S is an output
!&gt;          argument.  If FACT = 'F' and EQUED = 'Y', each element of S
!&gt;          must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if EQUED = 'N', B is not modified; if EQUED = 'Y',
!&gt;          B is overwritten by diag(S) * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X to
!&gt;          the original system of equations.  Note that if EQUED = 'Y',
!&gt;          A and B are modified on exit, and the solution to the
!&gt;          equilibrated system is inv(diag(S))*X.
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

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (3*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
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

<p>NAG Ltd.</p> <h3>subroutine sposvx (character fact, character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, character equed, real, dimension( * ) s, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SPOSVX computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOSVX uses the Cholesky factorization A = U**T*U or A = L*L**T to
!&gt; compute the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       diag(S) * A * diag(S) * inv(diag(S)) * X = diag(S) * B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the Cholesky decomposition is used to
!&gt;    factor the matrix A (after equilibration if FACT = 'E') as
!&gt;       A = U**T* U,  if UPLO = 'U', or
!&gt;       A = L * L**T,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix and L is a lower triangular
!&gt;    matrix.
!&gt;
!&gt; 3. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(S) so that it solves the original system before
!&gt;    equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  A and AF will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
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
!&gt;          On entry, the symmetric matrix A, except if FACT = 'F' and
!&gt;          EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AF is the factored form
!&gt;          of the equilibrated matrix diag(S)*A*diag(S).
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T of the equilibrated
!&gt;          matrix A (see the description of A for the form of the
!&gt;          equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;          The scale factors for A; not accessed if EQUED = 'N'.  S is
!&gt;          an input argument if FACT = 'F'; otherwise, S is an output
!&gt;          argument.  If FACT = 'F' and EQUED = 'Y', each element of S
!&gt;          must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if EQUED = 'N', B is not modified; if EQUED = 'Y',
!&gt;          B is overwritten by diag(S) * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X to
!&gt;          the original system of equations.  Note that if EQUED = 'Y',
!&gt;          A and B are modified on exit, and the solution to the
!&gt;          equilibrated system is inv(diag(S))*X.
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

<pre>!&gt;          WORK is REAL array, dimension (3*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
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

<p>NAG Ltd.</p> <h3>subroutine zposvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, character equed, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZPOSVX computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOSVX uses the Cholesky factorization A = U**H*U or A = L*L**H to
!&gt; compute the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;       diag(S) * A * diag(S) * inv(diag(S)) * X = diag(S) * B
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt; 2. If FACT = 'N' or 'E', the Cholesky decomposition is used to
!&gt;    factor the matrix A (after equilibration if FACT = 'E') as
!&gt;       A = U**H* U,  if UPLO = 'U', or
!&gt;       A = L * L**H,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix and L is a lower triangular
!&gt;    matrix.
!&gt;
!&gt; 3. If the leading principal minor of order i is not positive,
!&gt;    then the routine returns with INFO = i. Otherwise, the factored
!&gt;    form of A is used to estimate the condition number of the matrix
!&gt;    A.  If the reciprocal of the condition number is less than machine
!&gt;    precision, INFO = N+1 is returned as a warning, but the routine
!&gt;    still goes on to solve for X and compute error bounds as
!&gt;    described below.
!&gt;
!&gt; 4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt; 5. Iterative refinement is applied to improve the computed solution
!&gt;    matrix and calculate error bounds and backward error estimates
!&gt;    for it.
!&gt;
!&gt; 6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(S) so that it solves the original system before
!&gt;    equilibration.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;          Specifies whether or not the factored form of the matrix A is
!&gt;          supplied on entry, and if not, whether the matrix A should be
!&gt;          equilibrated before it is factored.
!&gt;          = 'F':  On entry, AF contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  A and AF will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AF and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AF and factored.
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
!&gt;          On entry, the Hermitian matrix A, except if FACT = 'F' and
!&gt;          EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;          If FACT = 'F', then AF is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H *U or A = L*L**H, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AF is the factored form
!&gt;          of the equilibrated matrix diag(S)*A*diag(S).
!&gt;
!&gt;          If FACT = 'N', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H *U or A = L*L**H of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AF is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H *U or A = L*L**H of the equilibrated
!&gt;          matrix A (see the description of A for the form of the
!&gt;          equilibrated matrix).
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;          The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;          Specifies the form of equilibration that was done.
!&gt;          = 'N':  No equilibration (always true if FACT = 'N').
!&gt;          = 'Y':  Equilibration was done, i.e., A has been replaced by
!&gt;                  diag(S) * A * diag(S).
!&gt;          EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;          output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;          The scale factors for A; not accessed if EQUED = 'N'.  S is
!&gt;          an input argument if FACT = 'F'; otherwise, S is an output
!&gt;          argument.  If FACT = 'F' and EQUED = 'Y', each element of S
!&gt;          must be positive.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS righthand side matrix B.
!&gt;          On exit, if EQUED = 'N', B is not modified; if EQUED = 'Y',
!&gt;          B is overwritten by diag(S) * B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          If INFO = 0 or INFO = N+1, the N-by-NRHS solution matrix X to
!&gt;          the original system of equations.  Note that if EQUED = 'Y',
!&gt;          A and B are modified on exit, and the solution to the
!&gt;          equilibrated system is inv(diag(S))*X.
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

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, and i is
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
