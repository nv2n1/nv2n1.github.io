---
title: "ppsvx(3)"
name: "ppsvx"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppsvx/"
description: "ppsvx – ppsvx: factor and solve, expert"
---

<p>ppsvx – ppsvx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cppsvx (fact, uplo, n, nrhs, ap, afp, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine dppsvx (fact, uplo, n, nrhs, ap, afp, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) DPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine sppsvx (fact, uplo, n, nrhs, ap, afp, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) SPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zppsvx (fact, uplo, n, nrhs, ap, afp, equed, s, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine cppsvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( * ) afp, character equed, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPPSVX uses the Cholesky factorization A = U**H*U or A = L*L**H to
!&gt; compute the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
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
!&gt;       A = U**H * U ,  if UPLO = 'U', or
!&gt;       A = L * L**H,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix, L is a lower triangular
!&gt;    matrix, and **H indicates conjugate transpose.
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
!&gt;          = 'F':  On entry, AFP contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  AP and AFP will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AFP and factored.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array, except if FACT = 'F'
!&gt;          and EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  The j-th column of A is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AFP is the factored
!&gt;          form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H * U or A = L * L**H of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H of the equilibrated
!&gt;          matrix A (see the description of AP for the form of the
!&gt;          equilibrated matrix).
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
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine dppsvx (character fact, character uplo, integer n, integer nrhs, double precision, dimension( * ) ap, double precision, dimension( * ) afp, character equed, double precision, dimension( * ) s, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPPSVX uses the Cholesky factorization A = U**T*U or A = L*L**T to
!&gt; compute the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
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
!&gt;          = 'F':  On entry, AFP contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  AP and AFP will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AFP and factored.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array, except if FACT = 'F'
!&gt;          and EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  The j-th column of A is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AFP is the factored
!&gt;          form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T * U or A = L * L**T of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T * U or A = L * L**T of the equilibrated
!&gt;          matrix A (see the description of AP for the form of the
!&gt;          equilibrated matrix).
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine sppsvx (character fact, character uplo, integer n, integer nrhs, real, dimension( * ) ap, real, dimension( * ) afp, character equed, real, dimension( * ) s, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPPSVX uses the Cholesky factorization A = U**T*U or A = L*L**T to
!&gt; compute the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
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
!&gt;          = 'F':  On entry, AFP contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  AP and AFP will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AFP and factored.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is REAL array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the symmetric matrix
!&gt;          A, packed columnwise in a linear array, except if FACT = 'F'
!&gt;          and EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  The j-th column of A is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is REAL array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AFP is the factored
!&gt;          form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T * U or A = L * L**T of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T * U or A = L * L**T of the equilibrated
!&gt;          matrix A (see the description of AP for the form of the
!&gt;          equilibrated matrix).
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zppsvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( * ) afp, character equed, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZPPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPPSVX uses the Cholesky factorization A = U**H * U or A = L * L**H to
!&gt; compute the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix stored in
!&gt; packed format and X and B are N-by-NRHS matrices.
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
!&gt;       A = U**H * U ,  if UPLO = 'U', or
!&gt;       A = L * L**H,  if UPLO = 'L',
!&gt;    where U is an upper triangular matrix, L is a lower triangular
!&gt;    matrix, and **H indicates conjugate transpose.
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
!&gt;          = 'F':  On entry, AFP contains the factored form of A.
!&gt;                  If EQUED = 'Y', the matrix A has been equilibrated
!&gt;                  with scaling factors given by S.  AP and AFP will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
!&gt;          = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;                  copied to AFP and factored.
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
<p><i>AP</i></p>

<pre>!&gt;          AP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          On entry, the upper or lower triangle of the Hermitian matrix
!&gt;          A, packed columnwise in a linear array, except if FACT = 'F'
!&gt;          and EQUED = 'Y', then A must contain the equilibrated matrix
!&gt;          diag(S)*A*diag(S).  The j-th column of A is stored in the
!&gt;          array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.  A is not modified if
!&gt;          FACT = 'F' or 'N', or if FACT = 'E' and EQUED = 'N' on exit.
!&gt;
!&gt;          On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;          diag(S)*A*diag(S).
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, in the same storage
!&gt;          format as A.  If EQUED .ne. 'N', then AFP is the factored
!&gt;          form of the equilibrated matrix A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H * U or A = L * L**H of the original
!&gt;          matrix A.
!&gt;
!&gt;          If FACT = 'E', then AFP is an output argument and on exit
!&gt;          returns the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H * U or A = L * L**H of the equilibrated
!&gt;          matrix A (see the description of AP for the form of the
!&gt;          equilibrated matrix).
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
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the Hermitian matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = conjg(aji))
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
