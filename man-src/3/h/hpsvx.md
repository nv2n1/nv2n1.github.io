---
title: "hpsvx(3)"
name: "hpsvx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hpsvx/"
description: "hpsvx – {hp,sp}svx: factor and solve, expert"
---

<p>hpsvx – {hp,sp}svx: factor and solve, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chpsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CHPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine cspsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) CSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine dspsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) DSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine sspsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, iwork, info) SSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zhpsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZHPSVX computes the solution to system of linear equations A * X = B for OTHER matrices subroutine zspsvx (fact, uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, rcond, ferr, berr, work, rwork, info) ZSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</p> <h2>Function Documentation</h2> <h3>subroutine chpsvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( * ) afp, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CHPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPSVX uses the diagonal pivoting factorization A = U*D*U**H or
!&gt; A = L*D*L**H to compute the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N Hermitian matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**H,  if UPLO = 'U', or
!&gt;       A = L * D * L**H,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is Hermitian and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form of
!&gt;                  A.  AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the Hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by CHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by CHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CHPTRF.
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
!&gt;          of D, as determined by CHPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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
!&gt; </pre> <h3>subroutine cspsvx (character fact, character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( * ) afp, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPSVX uses the diagonal pivoting factorization A = U*D*U**T or
!&gt; A = L*D*L**T to compute the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is symmetric and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form
!&gt;                  of A.  AP, AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by CSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by CSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by CSPTRF.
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
!&gt;          of D, as determined by CSPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine dspsvx (character fact, character uplo, integer n, integer nrhs, double precision, dimension( * ) ap, double precision, dimension( * ) afp, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPSVX uses the diagonal pivoting factorization A = U*D*U**T or
!&gt; A = L*D*L**T to compute the solution to a real system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is symmetric and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form of
!&gt;                  A.  AP, AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by DSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by DSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by DSPTRF.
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
!&gt;          of D, as determined by DSPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine sspsvx (character fact, character uplo, integer n, integer nrhs, real, dimension( * ) ap, real, dimension( * ) afp, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPSVX uses the diagonal pivoting factorization A = U*D*U**T or
!&gt; A = L*D*L**T to compute the solution to a real system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is symmetric and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form of
!&gt;                  A.  AP, AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is REAL array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by SSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by SSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by SSPTRF.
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
!&gt;          of D, as determined by SSPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h3>subroutine zhpsvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( * ) afp, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZHPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPSVX uses the diagonal pivoting factorization A = U*D*U**H or
!&gt; A = L*D*L**H to compute the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N Hermitian matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**H,  if UPLO = 'U', or
!&gt;       A = L * D * L**H,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is Hermitian and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form of
!&gt;                  A.  AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the Hermitian matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by ZHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**H or A = L*D*L**H as computed by ZHPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZHPTRF.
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
!&gt;          of D, as determined by ZHPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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
!&gt; </pre> <h3>subroutine zspsvx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( * ) afp, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZSPSVX computes the solution to system of linear equations A * X = B for OTHER matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPSVX uses the diagonal pivoting factorization A = U*D*U**T or
!&gt; A = L*D*L**T to compute the solution to a complex system of linear
!&gt; equations A * X = B, where A is an N-by-N symmetric matrix stored
!&gt; in packed format and X and B are N-by-NRHS matrices.
!&gt;
!&gt; Error bounds on the solution and a condition estimate are also
!&gt; provided.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt; The following steps are performed:
!&gt;
!&gt; 1. If FACT = 'N', the diagonal pivoting method is used to factor A as
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices and D is symmetric and block diagonal with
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
!&gt;          = 'F':  On entry, AFP and IPIV contain the factored form
!&gt;                  of A.  AP, AFP and IPIV will not be modified.
!&gt;          = 'N':  The matrix A will be copied to AFP and factored.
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
!&gt;          The upper or lower triangle of the symmetric matrix A, packed
!&gt;          columnwise in a linear array.  The j-th column of A is stored
!&gt;          in the array AP as follows:
!&gt;          if UPLO = 'U', AP(i + (j-1)*j/2) = A(i,j) for 1&lt;=i&lt;=j;
!&gt;          if UPLO = 'L', AP(i + (j-1)*(2*n-j)/2) = A(i,j) for j&lt;=i&lt;=n.
!&gt;          See below for further details.
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          If FACT = 'F', then AFP is an input argument and on entry
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by ZSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt;
!&gt;          If FACT = 'N', then AFP is an output argument and on exit
!&gt;          contains the block diagonal matrix D and the multipliers used
!&gt;          to obtain the factor U or L from the factorization
!&gt;          A = U*D*U**T or A = L*D*L**T as computed by ZSPTRF, stored as
!&gt;          a packed triangular matrix in the same storage format as A.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          If FACT = 'F', then IPIV is an input argument and on entry
!&gt;          contains details of the interchanges and the block structure
!&gt;          of D, as determined by ZSPTRF.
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
!&gt;          of D, as determined by ZSPTRF.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, and i is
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

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The packed storage scheme is illustrated by the following example
!&gt;  when N = 4, UPLO = 'U':
!&gt;
!&gt;  Two-dimensional storage of the symmetric matrix A:
!&gt;
!&gt;     a11 a12 a13 a14
!&gt;         a22 a23 a24
!&gt;             a33 a34     (aij = aji)
!&gt;                 a44
!&gt;
!&gt;  Packed storage of the upper triangle of A:
!&gt;
!&gt;  AP = [ a11, a12, a22, a13, a23, a33, a14, a24, a34, a44 ]
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
