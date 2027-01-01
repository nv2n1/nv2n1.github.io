---
title: "gtsvx(3)"
name: "gtsvx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtsvx/"
description: "gtsvx – gtsvx: factor and solve, expert"
---

<p>gtsvx – gtsvx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgtsvx (fact, trans, n, nrhs, dl, d, du, dlf, df, duf, du2, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CGTSVX computes the solution to system of linear equations A * X = B for GT matrices subroutine dgtsvx (fact, trans, n, nrhs, dl, d, du, dlf, df, duf, du2, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) DGTSVX computes the solution to system of linear equations A * X = B for GT matrices subroutine sgtsvx (fact, trans, n, nrhs, dl, d, du, dlf, df, duf, du2, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) SGTSVX computes the solution to system of linear equations A * X = B for GT matrices subroutine zgtsvx (fact, trans, n, nrhs, dl, d, du, dlf, df, duf, du2, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZGTSVX computes the solution to system of linear equations A * X = B for GT matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgtsvx (character fact, character trans, integer n, integer nrhs, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( * ) dlf, complex, dimension( * ) df, complex, dimension( * ) duf, complex, dimension( * ) du2, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGTSVX computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGTSVX uses the LU factorization to compute the solution to a complex
!&gt; system of linear equations A * X = B, A**T * X = B, or A**H * X = B,
!&gt; where A is a tridiagonal matrix of order N and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the LU decomposition is used to factor the matrix A
!&gt;    as A = L * U, where L is a product of permutation and unit lower
!&gt;    bidiagonal matrices and U is upper triangular with nonzeros in
!&gt;    only the main diagonal and first two superdiagonals.
!&gt;
!&gt; 2. If some U(i,i)=0, so that U is exactly singular, then the routine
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
!&gt;          = 'F':  DLF, DF, DUF, DU2, and IPIV contain the factored form
!&gt;                  of A; DL, D, DU, DLF, DF, DUF, DU2 and IPIV will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix will be copied to DLF, DF, and DUF
!&gt;                  and factored.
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
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The n diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) superdiagonal elements of A.
!&gt; </pre>
<p><i>DLF</i></p>

<pre>!&gt;          DLF is COMPLEX array, dimension (N-1)
!&gt;          If FACT = 'F', then DLF is an input argument and on entry
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A as computed by CGTTRF.
!&gt;
!&gt;          If FACT = 'N', then DLF is an output argument and on exit
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is COMPLEX array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt;
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DUF</i></p>

<pre>!&gt;          DUF is COMPLEX array, dimension (N-1)
!&gt;          If FACT = 'F', then DUF is an input argument and on entry
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt;
!&gt;          If FACT = 'N', then DUF is an output argument and on exit
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX array, dimension (N-2)
!&gt;          If FACT = 'F', then DU2 is an input argument and on entry
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt;
!&gt;          If FACT = 'N', then DU2 is an output argument and on exit
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the LU factorization of A as
!&gt;          computed by CGTTRF.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the LU factorization of A;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt;          IPIV(i) will always be either i or i+1; IPIV(i) = i indicates
!&gt;          a row interchange was not required.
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
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization
!&gt;                       has not been completed unless i = N, but the
!&gt;                       factor U is exactly singular, so the solution
!&gt;                       and error bounds could not be computed.
!&gt;                       RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine dgtsvx (character fact, character trans, integer n, integer nrhs, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( * ) dlf, double precision, dimension( * ) df, double precision, dimension( * ) duf, double precision, dimension( * ) du2, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGTSVX computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGTSVX uses the LU factorization to compute the solution to a real
!&gt; system of linear equations A * X = B or A**T * X = B,
!&gt; where A is a tridiagonal matrix of order N and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the LU decomposition is used to factor the matrix A
!&gt;    as A = L * U, where L is a product of permutation and unit lower
!&gt;    bidiagonal matrices and U is upper triangular with nonzeros in
!&gt;    only the main diagonal and first two superdiagonals.
!&gt;
!&gt; 2. If some U(i,i)=0, so that U is exactly singular, then the routine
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
!&gt;          = 'F':  DLF, DF, DUF, DU2, and IPIV contain the factored
!&gt;                  form of A; DL, D, DU, DLF, DF, DUF, DU2 and IPIV
!&gt;                  will not be modified.
!&gt;          = 'N':  The matrix will be copied to DLF, DF, and DUF
!&gt;                  and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) superdiagonal elements of A.
!&gt; </pre>
<p><i>DLF</i></p>

<pre>!&gt;          DLF is DOUBLE PRECISION array, dimension (N-1)
!&gt;          If FACT = 'F', then DLF is an input argument and on entry
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A as computed by DGTTRF.
!&gt;
!&gt;          If FACT = 'N', then DLF is an output argument and on exit
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is DOUBLE PRECISION array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt;
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DUF</i></p>

<pre>!&gt;          DUF is DOUBLE PRECISION array, dimension (N-1)
!&gt;          If FACT = 'F', then DUF is an input argument and on entry
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt;
!&gt;          If FACT = 'N', then DUF is an output argument and on exit
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is DOUBLE PRECISION array, dimension (N-2)
!&gt;          If FACT = 'F', then DU2 is an input argument and on entry
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt;
!&gt;          If FACT = 'N', then DU2 is an output argument and on exit
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the LU factorization of A as
!&gt;          computed by DGTTRF.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the LU factorization of A;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt;          IPIV(i) will always be either i or i+1; IPIV(i) = i indicates
!&gt;          a row interchange was not required.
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
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization
!&gt;                       has not been completed unless i = N, but the
!&gt;                       factor U is exactly singular, so the solution
!&gt;                       and error bounds could not be computed.
!&gt;                       RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine sgtsvx (character fact, character trans, integer n, integer nrhs, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( * ) dlf, real, dimension( * ) df, real, dimension( * ) duf, real, dimension( * ) du2, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGTSVX computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGTSVX uses the LU factorization to compute the solution to a real
!&gt; system of linear equations A * X = B or A**T * X = B,
!&gt; where A is a tridiagonal matrix of order N and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the LU decomposition is used to factor the matrix A
!&gt;    as A = L * U, where L is a product of permutation and unit lower
!&gt;    bidiagonal matrices and U is upper triangular with nonzeros in
!&gt;    only the main diagonal and first two superdiagonals.
!&gt;
!&gt; 2. If some U(i,i)=0, so that U is exactly singular, then the routine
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
!&gt;          = 'F':  DLF, DF, DUF, DU2, and IPIV contain the factored
!&gt;                  form of A; DL, D, DU, DLF, DF, DUF, DU2 and IPIV
!&gt;                  will not be modified.
!&gt;          = 'N':  The matrix will be copied to DLF, DF, and DUF
!&gt;                  and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;          Specifies the form of the system of equations:
!&gt;          = 'N':  A * X = B     (No transpose)
!&gt;          = 'T':  A**T * X = B  (Transpose)
!&gt;          = 'C':  A**H * X = B  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          The (n-1) superdiagonal elements of A.
!&gt; </pre>
<p><i>DLF</i></p>

<pre>!&gt;          DLF is REAL array, dimension (N-1)
!&gt;          If FACT = 'F', then DLF is an input argument and on entry
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A as computed by SGTTRF.
!&gt;
!&gt;          If FACT = 'N', then DLF is an output argument and on exit
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is REAL array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt;
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DUF</i></p>

<pre>!&gt;          DUF is REAL array, dimension (N-1)
!&gt;          If FACT = 'F', then DUF is an input argument and on entry
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt;
!&gt;          If FACT = 'N', then DUF is an output argument and on exit
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is REAL array, dimension (N-2)
!&gt;          If FACT = 'F', then DU2 is an input argument and on entry
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt;
!&gt;          If FACT = 'N', then DU2 is an output argument and on exit
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the LU factorization of A as
!&gt;          computed by SGTTRF.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the LU factorization of A;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt;          IPIV(i) will always be either i or i+1; IPIV(i) = i indicates
!&gt;          a row interchange was not required.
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
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization
!&gt;                       has not been completed unless i = N, but the
!&gt;                       factor U is exactly singular, so the solution
!&gt;                       and error bounds could not be computed.
!&gt;                       RCOND = 0 is returned.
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

<p>NAG Ltd.</p> <h3>subroutine zgtsvx (character fact, character trans, integer n, integer nrhs, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( * ) dlf, complex*16, dimension( * ) df, complex*16, dimension( * ) duf, complex*16, dimension( * ) du2, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGTSVX computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGTSVX uses the LU factorization to compute the solution to a complex
!&gt; system of linear equations A * X = B, A**T * X = B, or A**H * X = B,
!&gt; where A is a tridiagonal matrix of order N and X and B are N-by-NRHS
!&gt; matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the LU decomposition is used to factor the matrix A
!&gt;    as A = L * U, where L is a product of permutation and unit lower
!&gt;    bidiagonal matrices and U is upper triangular with nonzeros in
!&gt;    only the main diagonal and first two superdiagonals.
!&gt;
!&gt; 2. If some U(i,i)=0, so that U is exactly singular, then the routine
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
!&gt;          = 'F':  DLF, DF, DUF, DU2, and IPIV contain the factored form
!&gt;                  of A; DL, D, DU, DLF, DF, DUF, DU2 and IPIV will not
!&gt;                  be modified.
!&gt;          = 'N':  The matrix will be copied to DLF, DF, and DUF
!&gt;                  and factored.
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
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The n diagonal elements of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) superdiagonal elements of A.
!&gt; </pre>
<p><i>DLF</i></p>

<pre>!&gt;          DLF is COMPLEX*16 array, dimension (N-1)
!&gt;          If FACT = 'F', then DLF is an input argument and on entry
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A as computed by ZGTTRF.
!&gt;
!&gt;          If FACT = 'N', then DLF is an output argument and on exit
!&gt;          contains the (n-1) multipliers that define the matrix L from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is COMPLEX*16 array, dimension (N)
!&gt;          If FACT = 'F', then DF is an input argument and on entry
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt;
!&gt;          If FACT = 'N', then DF is an output argument and on exit
!&gt;          contains the n diagonal elements of the upper triangular
!&gt;          matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DUF</i></p>

<pre>!&gt;          DUF is COMPLEX*16 array, dimension (N-1)
!&gt;          If FACT = 'F', then DUF is an input argument and on entry
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt;
!&gt;          If FACT = 'N', then DUF is an output argument and on exit
!&gt;          contains the (n-1) elements of the first superdiagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX*16 array, dimension (N-2)
!&gt;          If FACT = 'F', then DU2 is an input argument and on entry
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt;
!&gt;          If FACT = 'N', then DU2 is an output argument and on exit
!&gt;          contains the (n-2) elements of the second superdiagonal of
!&gt;          U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains the pivot indices from the LU factorization of A as
!&gt;          computed by ZGTTRF.
!&gt;
!&gt;          If FACT = 'N', then IPIV is an output argument and on exit
!&gt;          contains the pivot indices from the LU factorization of A;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt;          IPIV(i) will always be either i or i+1; IPIV(i) = i indicates
!&gt;          a row interchange was not required.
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
!&gt;                &lt;= N:  U(i,i) is exactly zero.  The factorization
!&gt;                       has not been completed unless i = N, but the
!&gt;                       factor U is exactly singular, so the solution
!&gt;                       and error bounds could not be computed.
!&gt;                       RCOND = 0 is returned.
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
