---
title: "gbsvxx(3)"
name: "gbsvxx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gbsvxx/"
description: "gbsvxx – gbsvxx: factor and solve, extra precise"
---

<p>gbsvxx – gbsvxx: factor and solve, extra precise</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgbsvxx (fact, trans, n, kl, ku, nrhs, ab, ldab, afb, ldafb, ipiv, equed, r, c, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) CGBSVXX computes the solution to system of linear equations A * X = B for GB matrices subroutine dgbsvxx (fact, trans, n, kl, ku, nrhs, ab, ldab, afb, ldafb, ipiv, equed, r, c, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) DGBSVXX computes the solution to system of linear equations A * X = B for GB matrices subroutine sgbsvxx (fact, trans, n, kl, ku, nrhs, ab, ldab, afb, ldafb, ipiv, equed, r, c, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) SGBSVXX computes the solution to system of linear equations A * X = B for GB matrices subroutine zgbsvxx (fact, trans, n, kl, ku, nrhs, ab, ldab, afb, ldafb, ipiv, equed, r, c, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) ZGBSVXX computes the solution to system of linear equations A * X = B for GB matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgbsvxx (character fact, character trans, integer n, integer kl, integer ku, integer nrhs, complex, dimension( ldab, * ) ab, integer ldab, complex, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, character equed, real, dimension( * ) r, real, dimension( * ) c, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx , * ) x, integer ldx, real rcond, real rpvgrw, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CGBSVXX computes the solution to system of linear equations A * X = B for GB matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CGBSVXX uses the LU factorization to compute the solution to a
!&gt;    complex system of linear equations  A * X = B,  where A is an
!&gt;    N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. CGBSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    CGBSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    CGBSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what CGBSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;      TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;      TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;      A = P * L * U,
!&gt;
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt;    3. If some U(i,i)=0, so that U is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND). If the reciprocal of the condition number is less
!&gt;    than machine precision, the routine still goes on to solve for X
!&gt;    and compute error bounds as described below.
!&gt;
!&gt;    4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt;    5. By default (unless PARAMS(LA_LINRX_ITREF_I) is set to zero),
!&gt;    the routine will use iterative refinement to try to get a small
!&gt;    error and error bounds.  Refinement calculates the residual to at
!&gt;    least twice the working precision.
!&gt;
!&gt;    6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;     Specifies whether or not the factored form of the matrix A is
!&gt;     supplied on entry, and if not, whether the matrix A should be
!&gt;     equilibrated before it is factored.
!&gt;       = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;               If EQUED is not 'N', the matrix A has been
!&gt;               equilibrated with scaling factors given by R and C.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt;
!&gt;     If FACT = 'F' and EQUED is not 'N', then AB must have been
!&gt;     equilibrated by the scaling factors in R and/or C.  AB is not
!&gt;     modified if FACT = 'F' or 'N', or if FACT = 'E' and
!&gt;     EQUED = 'N' on exit.
!&gt;
!&gt;     On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;     EQUED = 'R':  A := diag(R) * A
!&gt;     EQUED = 'C':  A := A * diag(C)
!&gt;     EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX array, dimension (LDAFB,N)
!&gt;     If FACT = 'F', then AFB is an input argument and on entry
!&gt;     contains details of the LU factorization of the band matrix
!&gt;     A, as computed by CGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.  If EQUED .ne. 'N', then AFB is
!&gt;     the factored form of the equilibrated matrix A.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A (see the description of A for
!&gt;     the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     as computed by CGETRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;               diag(R).
!&gt;       = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;               by diag(C).
!&gt;       = 'B':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(R) * A * diag(C).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (N)
!&gt;     The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;     multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;     is not accessed.  R is an input argument if FACT = 'F';
!&gt;     otherwise, R is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'R' or 'B', each element of R must be positive.
!&gt;     If R is output, each element of R is a power of the radix.
!&gt;     If R is input, each element of R should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;     multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;     is not accessed.  C is an input argument if FACT = 'F';
!&gt;     otherwise, C is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'C' or 'B', each element of C must be positive.
!&gt;     If C is output, each element of C is a power of the radix.
!&gt;     If C is input, each element of C should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;        diag(R)*B;
!&gt;     if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;        overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit
!&gt;     if EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(C))*X if TRANS = 'N' and EQUED = 'C' or 'B', or
!&gt;     inv(diag(R))*X if TRANS = 'T' or 'C' and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;     Reciprocal scaled condition number.  This is an estimate of the
!&gt;     reciprocal Skeel condition number of the matrix A after
!&gt;     equilibration (if done).  If this is less than the machine
!&gt;     precision (in particular, if it is zero), the matrix is singular
!&gt;     to working precision.  Note that the error may still be small even
!&gt;     if this number is very small and the matrix appears ill-
!&gt;     conditioned.
!&gt; </pre>
<p><i>RPVGRW</i></p>

<pre>!&gt;          RPVGRW is REAL
!&gt;     Reciprocal pivot growth.  On exit, this contains the reciprocal
!&gt;     pivot growth factor norm(A)/norm(U). The 
!&gt;     norm is used.  If this is much less than 1, then the stability of
!&gt;     the LU factorization of the (equilibrated) matrix A could be poor.
!&gt;     This also means that the solution X, estimated condition numbers,
!&gt;     and error bounds could be unreliable. If factorization fails with
!&gt;     0&lt;INFO&lt;=N, then this contains the reciprocal pivot growth factor
!&gt;     for the leading INFO columns of A.  In CGESVX, this quantity is
!&gt;     returned in RWORK(1).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;     Componentwise relative backward error.  This is the
!&gt;     componentwise relative backward error of each solution vector X(j)
!&gt;     (i.e., the smallest relative change in any element of A or B that
!&gt;     makes X(j) an exact solution).
!&gt; </pre>
<p><i>N_ERR_BNDS</i></p>

<pre>!&gt;          N_ERR_BNDS is INTEGER
!&gt;     Number of error bounds to return for each right hand side
!&gt;     and each type (normwise or componentwise).  See ERR_BNDS_NORM and
!&gt;     ERR_BNDS_COMP below.
!&gt; </pre>
<p><i>ERR_BNDS_NORM</i></p>

<pre>!&gt;          ERR_BNDS_NORM is REAL array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     normwise relative error, which is defined as follows:
!&gt;
!&gt;     Normwise relative error in the ith solution vector:
!&gt;             max_j (abs(XTRUE(j,i) - X(j,i)))
!&gt;            ------------------------------
!&gt;                  max_j abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the type of error information as described
!&gt;     below. There currently are up to three pieces of information
!&gt;     returned.
!&gt;
!&gt;     The first index in ERR_BNDS_NORM(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_NORM(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * slamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * slamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated normwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * slamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*A, where S scales each row by a power of the
!&gt;              radix so all absolute row sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>ERR_BNDS_COMP</i></p>

<pre>!&gt;          ERR_BNDS_COMP is REAL array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     componentwise relative error, which is defined as follows:
!&gt;
!&gt;     Componentwise relative error in the ith solution vector:
!&gt;                    abs(XTRUE(j,i) - X(j,i))
!&gt;             max_j ----------------------
!&gt;                         abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the right-hand side i (on which the
!&gt;     componentwise relative error depends), and the type of error
!&gt;     information as described below. There currently are up to three
!&gt;     pieces of information returned for each right-hand side. If
!&gt;     componentwise accuracy is not requested (PARAMS(3) = 0.0), then
!&gt;     ERR_BNDS_COMP is not accessed.  If N_ERR_BNDS &lt; 3, then at most
!&gt;     the first (:,N_ERR_BNDS) entries are returned.
!&gt;
!&gt;     The first index in ERR_BNDS_COMP(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_COMP(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * slamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * slamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated componentwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * slamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*(A*diag(x)), where x is the solution for the
!&gt;              current right-hand side and S scales each row of
!&gt;              A*diag(x) by a power of the radix so all absolute row
!&gt;              sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>NPARAMS</i></p>

<pre>!&gt;          NPARAMS is INTEGER
!&gt;     Specifies the number of parameters set in PARAMS.  If &lt;= 0, the
!&gt;     PARAMS array is never referenced and default values are used.
!&gt; </pre>
<p><i>PARAMS</i></p>

<pre>!&gt;          PARAMS is REAL array, dimension NPARAMS
!&gt;     Specifies algorithm parameters.  If an entry is &lt; 0.0, then
!&gt;     that entry will be filled with default value used for that
!&gt;     parameter.  Only positions up to NPARAMS are accessed; defaults
!&gt;     are used for higher-numbered parameters.
!&gt;
!&gt;       PARAMS(LA_LINRX_ITREF_I = 1) : Whether to perform iterative
!&gt;            refinement or not.
!&gt;         Default: 1.0
!&gt;            = 0.0:  No refinement is performed, and no error bounds are
!&gt;                    computed.
!&gt;            = 1.0:  Use the double-precision refinement algorithm,
!&gt;                    possibly with doubled-single computations if the
!&gt;                    compilation environment does not support DOUBLE
!&gt;                    PRECISION.
!&gt;              (other values are reserved for future use)
!&gt;
!&gt;       PARAMS(LA_LINRX_ITHRESH_I = 2) : Maximum number of residual
!&gt;            computations allowed for refinement.
!&gt;         Default: 10
!&gt;         Aggressive: Set to 100 to permit convergence using approximate
!&gt;                     factorizations or factorizations other than LU. If
!&gt;                     the factorization uses a technique other than
!&gt;                     Gaussian elimination, the guarantees in
!&gt;                     err_bnds_norm and err_bnds_comp may no longer be
!&gt;                     trustworthy.
!&gt;
!&gt;       PARAMS(LA_LINRX_CWISE_I = 3) : Flag determining if the code
!&gt;            will attempt to find a solution with small componentwise
!&gt;            relative error in the double-precision algorithm.  Positive
!&gt;            is true, 0.0 is false.
!&gt;         Default: 1.0 (attempt componentwise convergence)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit. The solution to every right-hand side is
!&gt;         guaranteed.
!&gt;       &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;       &gt; 0 and &lt;= N:  U(INFO,INFO) is exactly zero.  The factorization
!&gt;         has been completed, but the factor U is exactly singular, so
!&gt;         the solution and error bounds could not be computed. RCOND = 0
!&gt;         is returned.
!&gt;       = N+J: The solution corresponding to the Jth right-hand side is
!&gt;         not guaranteed. The solutions corresponding to other right-
!&gt;         hand sides K with K &gt; J may not be guaranteed as well, but
!&gt;         only the first such right-hand side is reported. If a small
!&gt;         componentwise error is not requested (PARAMS(3) = 0.0) then
!&gt;         the Jth right-hand side is the first with a normwise error
!&gt;         bound that is not guaranteed (the smallest J such
!&gt;         that ERR_BNDS_NORM(J,1) = 0.0). By default (PARAMS(3) = 1.0)
!&gt;         the Jth right-hand side is the first with either a normwise or
!&gt;         componentwise error bound that is not guaranteed (the smallest
!&gt;         J such that either ERR_BNDS_NORM(J,1) = 0.0 or
!&gt;         ERR_BNDS_COMP(J,1) = 0.0). See the definition of
!&gt;         ERR_BNDS_NORM(:,1) and ERR_BNDS_COMP(:,1). To get information
!&gt;         about all of the right-hand sides check ERR_BNDS_NORM or
!&gt;         ERR_BNDS_COMP.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgbsvxx (character fact, character trans, integer n, integer kl, integer ku, integer nrhs, double precision, dimension( ldab, * ) ab, integer ldab, double precision, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) r, double precision, dimension( * ) c, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx , * ) x, integer ldx, double precision rcond, double precision rpvgrw, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> DGBSVXX computes the solution to system of linear equations A * X = B for GB matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DGBSVXX uses the LU factorization to compute the solution to a
!&gt;    double precision system of linear equations  A * X = B,  where A is an
!&gt;    N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. DGBSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    DGBSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    DGBSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what DGBSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', double precision scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;      TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;      TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;      A = P * L * U,
!&gt;
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt;    3. If some U(i,i)=0, so that U is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND). If the reciprocal of the condition number is less
!&gt;    than machine precision, the routine still goes on to solve for X
!&gt;    and compute error bounds as described below.
!&gt;
!&gt;    4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt;    5. By default (unless PARAMS(LA_LINRX_ITREF_I) is set to zero),
!&gt;    the routine will use iterative refinement to try to get a small
!&gt;    error and error bounds.  Refinement calculates the residual to at
!&gt;    least twice the working precision.
!&gt;
!&gt;    6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;     Specifies whether or not the factored form of the matrix A is
!&gt;     supplied on entry, and if not, whether the matrix A should be
!&gt;     equilibrated before it is factored.
!&gt;       = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;               If EQUED is not 'N', the matrix A has been
!&gt;               equilibrated with scaling factors given by R and C.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is DOUBLE PRECISION array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt;
!&gt;     If FACT = 'F' and EQUED is not 'N', then AB must have been
!&gt;     equilibrated by the scaling factors in R and/or C.  AB is not
!&gt;     modified if FACT = 'F' or 'N', or if FACT = 'E' and
!&gt;     EQUED = 'N' on exit.
!&gt;
!&gt;     On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;     EQUED = 'R':  A := diag(R) * A
!&gt;     EQUED = 'C':  A := A * diag(C)
!&gt;     EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is DOUBLE PRECISION array, dimension (LDAFB,N)
!&gt;     If FACT = 'F', then AFB is an input argument and on entry
!&gt;     contains details of the LU factorization of the band matrix
!&gt;     A, as computed by DGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.  If EQUED .ne. 'N', then AFB is
!&gt;     the factored form of the equilibrated matrix A.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A (see the description of A for
!&gt;     the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     as computed by DGETRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;               diag(R).
!&gt;       = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;               by diag(C).
!&gt;       = 'B':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(R) * A * diag(C).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (N)
!&gt;     The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;     multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;     is not accessed.  R is an input argument if FACT = 'F';
!&gt;     otherwise, R is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'R' or 'B', each element of R must be positive.
!&gt;     If R is output, each element of R is a power of the radix.
!&gt;     If R is input, each element of R should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;     multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;     is not accessed.  C is an input argument if FACT = 'F';
!&gt;     otherwise, C is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'C' or 'B', each element of C must be positive.
!&gt;     If C is output, each element of C is a power of the radix.
!&gt;     If C is input, each element of C should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;        diag(R)*B;
!&gt;     if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;        overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit
!&gt;     if EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(C))*X if TRANS = 'N' and EQUED = 'C' or 'B', or
!&gt;     inv(diag(R))*X if TRANS = 'T' or 'C' and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;     Reciprocal scaled condition number.  This is an estimate of the
!&gt;     reciprocal Skeel condition number of the matrix A after
!&gt;     equilibration (if done).  If this is less than the machine
!&gt;     precision (in particular, if it is zero), the matrix is singular
!&gt;     to working precision.  Note that the error may still be small even
!&gt;     if this number is very small and the matrix appears ill-
!&gt;     conditioned.
!&gt; </pre>
<p><i>RPVGRW</i></p>

<pre>!&gt;          RPVGRW is DOUBLE PRECISION
!&gt;     Reciprocal pivot growth.  On exit, this contains the reciprocal
!&gt;     pivot growth factor norm(A)/norm(U). The 
!&gt;     norm is used.  If this is much less than 1, then the stability of
!&gt;     the LU factorization of the (equilibrated) matrix A could be poor.
!&gt;     This also means that the solution X, estimated condition numbers,
!&gt;     and error bounds could be unreliable. If factorization fails with
!&gt;     0&lt;INFO&lt;=N, then this contains the reciprocal pivot growth factor
!&gt;     for the leading INFO columns of A.  In DGESVX, this quantity is
!&gt;     returned in WORK(1).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     Componentwise relative backward error.  This is the
!&gt;     componentwise relative backward error of each solution vector X(j)
!&gt;     (i.e., the smallest relative change in any element of A or B that
!&gt;     makes X(j) an exact solution).
!&gt; </pre>
<p><i>N_ERR_BNDS</i></p>

<pre>!&gt;          N_ERR_BNDS is INTEGER
!&gt;     Number of error bounds to return for each right hand side
!&gt;     and each type (normwise or componentwise).  See ERR_BNDS_NORM and
!&gt;     ERR_BNDS_COMP below.
!&gt; </pre>
<p><i>ERR_BNDS_NORM</i></p>

<pre>!&gt;          ERR_BNDS_NORM is DOUBLE PRECISION array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     normwise relative error, which is defined as follows:
!&gt;
!&gt;     Normwise relative error in the ith solution vector:
!&gt;             max_j (abs(XTRUE(j,i) - X(j,i)))
!&gt;            ------------------------------
!&gt;                  max_j abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the type of error information as described
!&gt;     below. There currently are up to three pieces of information
!&gt;     returned.
!&gt;
!&gt;     The first index in ERR_BNDS_NORM(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_NORM(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated normwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * dlamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*A, where S scales each row by a power of the
!&gt;              radix so all absolute row sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>ERR_BNDS_COMP</i></p>

<pre>!&gt;          ERR_BNDS_COMP is DOUBLE PRECISION array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     componentwise relative error, which is defined as follows:
!&gt;
!&gt;     Componentwise relative error in the ith solution vector:
!&gt;                    abs(XTRUE(j,i) - X(j,i))
!&gt;             max_j ----------------------
!&gt;                         abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the right-hand side i (on which the
!&gt;     componentwise relative error depends), and the type of error
!&gt;     information as described below. There currently are up to three
!&gt;     pieces of information returned for each right-hand side. If
!&gt;     componentwise accuracy is not requested (PARAMS(3) = 0.0), then
!&gt;     ERR_BNDS_COMP is not accessed.  If N_ERR_BNDS &lt; 3, then at most
!&gt;     the first (:,N_ERR_BNDS) entries are returned.
!&gt;
!&gt;     The first index in ERR_BNDS_COMP(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_COMP(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated componentwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * dlamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*(A*diag(x)), where x is the solution for the
!&gt;              current right-hand side and S scales each row of
!&gt;              A*diag(x) by a power of the radix so all absolute row
!&gt;              sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>NPARAMS</i></p>

<pre>!&gt;          NPARAMS is INTEGER
!&gt;     Specifies the number of parameters set in PARAMS.  If &lt;= 0, the
!&gt;     PARAMS array is never referenced and default values are used.
!&gt; </pre>
<p><i>PARAMS</i></p>

<pre>!&gt;          PARAMS is DOUBLE PRECISION array, dimension (NPARAMS)
!&gt;     Specifies algorithm parameters.  If an entry is &lt; 0.0, then
!&gt;     that entry will be filled with default value used for that
!&gt;     parameter.  Only positions up to NPARAMS are accessed; defaults
!&gt;     are used for higher-numbered parameters.
!&gt;
!&gt;       PARAMS(LA_LINRX_ITREF_I = 1) : Whether to perform iterative
!&gt;            refinement or not.
!&gt;         Default: 1.0D+0
!&gt;            = 0.0:  No refinement is performed, and no error bounds are
!&gt;                    computed.
!&gt;            = 1.0:  Use the extra-precise refinement algorithm.
!&gt;              (other values are reserved for future use)
!&gt;
!&gt;       PARAMS(LA_LINRX_ITHRESH_I = 2) : Maximum number of residual
!&gt;            computations allowed for refinement.
!&gt;         Default: 10
!&gt;         Aggressive: Set to 100 to permit convergence using approximate
!&gt;                     factorizations or factorizations other than LU. If
!&gt;                     the factorization uses a technique other than
!&gt;                     Gaussian elimination, the guarantees in
!&gt;                     err_bnds_norm and err_bnds_comp may no longer be
!&gt;                     trustworthy.
!&gt;
!&gt;       PARAMS(LA_LINRX_CWISE_I = 3) : Flag determining if the code
!&gt;            will attempt to find a solution with small componentwise
!&gt;            relative error in the double-precision algorithm.  Positive
!&gt;            is true, 0.0 is false.
!&gt;         Default: 1.0 (attempt componentwise convergence)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit. The solution to every right-hand side is
!&gt;         guaranteed.
!&gt;       &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;       &gt; 0 and &lt;= N:  U(INFO,INFO) is exactly zero.  The factorization
!&gt;         has been completed, but the factor U is exactly singular, so
!&gt;         the solution and error bounds could not be computed. RCOND = 0
!&gt;         is returned.
!&gt;       = N+J: The solution corresponding to the Jth right-hand side is
!&gt;         not guaranteed. The solutions corresponding to other right-
!&gt;         hand sides K with K &gt; J may not be guaranteed as well, but
!&gt;         only the first such right-hand side is reported. If a small
!&gt;         componentwise error is not requested (PARAMS(3) = 0.0) then
!&gt;         the Jth right-hand side is the first with a normwise error
!&gt;         bound that is not guaranteed (the smallest J such
!&gt;         that ERR_BNDS_NORM(J,1) = 0.0). By default (PARAMS(3) = 1.0)
!&gt;         the Jth right-hand side is the first with either a normwise or
!&gt;         componentwise error bound that is not guaranteed (the smallest
!&gt;         J such that either ERR_BNDS_NORM(J,1) = 0.0 or
!&gt;         ERR_BNDS_COMP(J,1) = 0.0). See the definition of
!&gt;         ERR_BNDS_NORM(:,1) and ERR_BNDS_COMP(:,1). To get information
!&gt;         about all of the right-hand sides check ERR_BNDS_NORM or
!&gt;         ERR_BNDS_COMP.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgbsvxx (character fact, character trans, integer n, integer kl, integer ku, integer nrhs, real, dimension( ldab, * ) ab, integer ldab, real, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, character equed, real, dimension( * ) r, real, dimension( * ) c, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx , * ) x, integer ldx, real rcond, real rpvgrw, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b> SGBSVXX computes the solution to system of linear equations A * X = B for GB matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SGBSVXX uses the LU factorization to compute the solution to a
!&gt;    real system of linear equations  A * X = B,  where A is an
!&gt;    N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. SGBSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    SGBSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    SGBSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what SGBSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;      TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;      TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;      A = P * L * U,
!&gt;
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt;    3. If some U(i,i)=0, so that U is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND). If the reciprocal of the condition number is less
!&gt;    than machine precision, the routine still goes on to solve for X
!&gt;    and compute error bounds as described below.
!&gt;
!&gt;    4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt;    5. By default (unless PARAMS(LA_LINRX_ITREF_I) is set to zero),
!&gt;    the routine will use iterative refinement to try to get a small
!&gt;    error and error bounds.  Refinement calculates the residual to at
!&gt;    least twice the working precision.
!&gt;
!&gt;    6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;     Specifies whether or not the factored form of the matrix A is
!&gt;     supplied on entry, and if not, whether the matrix A should be
!&gt;     equilibrated before it is factored.
!&gt;       = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;               If EQUED is not 'N', the matrix A has been
!&gt;               equilibrated with scaling factors given by R and C.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is REAL array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt;
!&gt;     If FACT = 'F' and EQUED is not 'N', then AB must have been
!&gt;     equilibrated by the scaling factors in R and/or C.  AB is not
!&gt;     modified if FACT = 'F' or 'N', or if FACT = 'E' and
!&gt;     EQUED = 'N' on exit.
!&gt;
!&gt;     On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;     EQUED = 'R':  A := diag(R) * A
!&gt;     EQUED = 'C':  A := A * diag(C)
!&gt;     EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is REAL array, dimension (LDAFB,N)
!&gt;     If FACT = 'F', then AFB is an input argument and on entry
!&gt;     contains details of the LU factorization of the band matrix
!&gt;     A, as computed by SGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.  If EQUED .ne. 'N', then AFB is
!&gt;     the factored form of the equilibrated matrix A.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A (see the description of A for
!&gt;     the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     as computed by SGETRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;               diag(R).
!&gt;       = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;               by diag(C).
!&gt;       = 'B':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(R) * A * diag(C).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is REAL array, dimension (N)
!&gt;     The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;     multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;     is not accessed.  R is an input argument if FACT = 'F';
!&gt;     otherwise, R is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'R' or 'B', each element of R must be positive.
!&gt;     If R is output, each element of R is a power of the radix.
!&gt;     If R is input, each element of R should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;     multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;     is not accessed.  C is an input argument if FACT = 'F';
!&gt;     otherwise, C is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'C' or 'B', each element of C must be positive.
!&gt;     If C is output, each element of C is a power of the radix.
!&gt;     If C is input, each element of C should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;        diag(R)*B;
!&gt;     if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;        overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit
!&gt;     if EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(C))*X if TRANS = 'N' and EQUED = 'C' or 'B', or
!&gt;     inv(diag(R))*X if TRANS = 'T' or 'C' and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is REAL
!&gt;     Reciprocal scaled condition number.  This is an estimate of the
!&gt;     reciprocal Skeel condition number of the matrix A after
!&gt;     equilibration (if done).  If this is less than the machine
!&gt;     precision (in particular, if it is zero), the matrix is singular
!&gt;     to working precision.  Note that the error may still be small even
!&gt;     if this number is very small and the matrix appears ill-
!&gt;     conditioned.
!&gt; </pre>
<p><i>RPVGRW</i></p>

<pre>!&gt;          RPVGRW is REAL
!&gt;     Reciprocal pivot growth.  On exit, this contains the reciprocal
!&gt;     pivot growth factor norm(A)/norm(U). The 
!&gt;     norm is used.  If this is much less than 1, then the stability of
!&gt;     the LU factorization of the (equilibrated) matrix A could be poor.
!&gt;     This also means that the solution X, estimated condition numbers,
!&gt;     and error bounds could be unreliable. If factorization fails with
!&gt;     0&lt;INFO&lt;=N, then this contains the reciprocal pivot growth factor
!&gt;     for the leading INFO columns of A.  In SGESVX, this quantity is
!&gt;     returned in WORK(1).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;     Componentwise relative backward error.  This is the
!&gt;     componentwise relative backward error of each solution vector X(j)
!&gt;     (i.e., the smallest relative change in any element of A or B that
!&gt;     makes X(j) an exact solution).
!&gt; </pre>
<p><i>N_ERR_BNDS</i></p>

<pre>!&gt;          N_ERR_BNDS is INTEGER
!&gt;     Number of error bounds to return for each right hand side
!&gt;     and each type (normwise or componentwise).  See ERR_BNDS_NORM and
!&gt;     ERR_BNDS_COMP below.
!&gt; </pre>
<p><i>ERR_BNDS_NORM</i></p>

<pre>!&gt;          ERR_BNDS_NORM is REAL array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     normwise relative error, which is defined as follows:
!&gt;
!&gt;     Normwise relative error in the ith solution vector:
!&gt;             max_j (abs(XTRUE(j,i) - X(j,i)))
!&gt;            ------------------------------
!&gt;                  max_j abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the type of error information as described
!&gt;     below. There currently are up to three pieces of information
!&gt;     returned.
!&gt;
!&gt;     The first index in ERR_BNDS_NORM(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_NORM(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * slamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * slamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated normwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * slamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*A, where S scales each row by a power of the
!&gt;              radix so all absolute row sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>ERR_BNDS_COMP</i></p>

<pre>!&gt;          ERR_BNDS_COMP is REAL array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     componentwise relative error, which is defined as follows:
!&gt;
!&gt;     Componentwise relative error in the ith solution vector:
!&gt;                    abs(XTRUE(j,i) - X(j,i))
!&gt;             max_j ----------------------
!&gt;                         abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the right-hand side i (on which the
!&gt;     componentwise relative error depends), and the type of error
!&gt;     information as described below. There currently are up to three
!&gt;     pieces of information returned for each right-hand side. If
!&gt;     componentwise accuracy is not requested (PARAMS(3) = 0.0), then
!&gt;     ERR_BNDS_COMP is not accessed.  If N_ERR_BNDS &lt; 3, then at most
!&gt;     the first (:,N_ERR_BNDS) entries are returned.
!&gt;
!&gt;     The first index in ERR_BNDS_COMP(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_COMP(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * slamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * slamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated componentwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * slamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*(A*diag(x)), where x is the solution for the
!&gt;              current right-hand side and S scales each row of
!&gt;              A*diag(x) by a power of the radix so all absolute row
!&gt;              sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>NPARAMS</i></p>

<pre>!&gt;          NPARAMS is INTEGER
!&gt;     Specifies the number of parameters set in PARAMS.  If &lt;= 0, the
!&gt;     PARAMS array is never referenced and default values are used.
!&gt; </pre>
<p><i>PARAMS</i></p>

<pre>!&gt;          PARAMS is REAL array, dimension NPARAMS
!&gt;     Specifies algorithm parameters.  If an entry is &lt; 0.0, then
!&gt;     that entry will be filled with default value used for that
!&gt;     parameter.  Only positions up to NPARAMS are accessed; defaults
!&gt;     are used for higher-numbered parameters.
!&gt;
!&gt;       PARAMS(LA_LINRX_ITREF_I = 1) : Whether to perform iterative
!&gt;            refinement or not.
!&gt;         Default: 1.0
!&gt;            = 0.0:  No refinement is performed, and no error bounds are
!&gt;                    computed.
!&gt;            = 1.0:  Use the double-precision refinement algorithm,
!&gt;                    possibly with doubled-single computations if the
!&gt;                    compilation environment does not support DOUBLE
!&gt;                    PRECISION.
!&gt;              (other values are reserved for future use)
!&gt;
!&gt;       PARAMS(LA_LINRX_ITHRESH_I = 2) : Maximum number of residual
!&gt;            computations allowed for refinement.
!&gt;         Default: 10
!&gt;         Aggressive: Set to 100 to permit convergence using approximate
!&gt;                     factorizations or factorizations other than LU. If
!&gt;                     the factorization uses a technique other than
!&gt;                     Gaussian elimination, the guarantees in
!&gt;                     err_bnds_norm and err_bnds_comp may no longer be
!&gt;                     trustworthy.
!&gt;
!&gt;       PARAMS(LA_LINRX_CWISE_I = 3) : Flag determining if the code
!&gt;            will attempt to find a solution with small componentwise
!&gt;            relative error in the double-precision algorithm.  Positive
!&gt;            is true, 0.0 is false.
!&gt;         Default: 1.0 (attempt componentwise convergence)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (4*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit. The solution to every right-hand side is
!&gt;         guaranteed.
!&gt;       &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;       &gt; 0 and &lt;= N:  U(INFO,INFO) is exactly zero.  The factorization
!&gt;         has been completed, but the factor U is exactly singular, so
!&gt;         the solution and error bounds could not be computed. RCOND = 0
!&gt;         is returned.
!&gt;       = N+J: The solution corresponding to the Jth right-hand side is
!&gt;         not guaranteed. The solutions corresponding to other right-
!&gt;         hand sides K with K &gt; J may not be guaranteed as well, but
!&gt;         only the first such right-hand side is reported. If a small
!&gt;         componentwise error is not requested (PARAMS(3) = 0.0) then
!&gt;         the Jth right-hand side is the first with a normwise error
!&gt;         bound that is not guaranteed (the smallest J such
!&gt;         that ERR_BNDS_NORM(J,1) = 0.0). By default (PARAMS(3) = 1.0)
!&gt;         the Jth right-hand side is the first with either a normwise or
!&gt;         componentwise error bound that is not guaranteed (the smallest
!&gt;         J such that either ERR_BNDS_NORM(J,1) = 0.0 or
!&gt;         ERR_BNDS_COMP(J,1) = 0.0). See the definition of
!&gt;         ERR_BNDS_NORM(:,1) and ERR_BNDS_COMP(:,1). To get information
!&gt;         about all of the right-hand sides check ERR_BNDS_NORM or
!&gt;         ERR_BNDS_COMP.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgbsvxx (character fact, character trans, integer n, integer kl, integer ku, integer nrhs, complex*16, dimension( ldab, * ) ab, integer ldab, complex*16, dimension( ldafb, * ) afb, integer ldafb, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) r, double precision, dimension( * ) c, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx , * ) x, integer ldx, double precision rcond, double precision rpvgrw, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZGBSVXX computes the solution to system of linear equations A * X = B for GB matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZGBSVXX uses the LU factorization to compute the solution to a
!&gt;    complex*16 system of linear equations  A * X = B,  where A is an
!&gt;    N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. ZGBSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    ZGBSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    ZGBSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what ZGBSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', double precision scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      TRANS = 'N':  diag(R)*A*diag(C)     *inv(diag(C))*X = diag(R)*B
!&gt;      TRANS = 'T': (diag(R)*A*diag(C))**T *inv(diag(R))*X = diag(C)*B
!&gt;      TRANS = 'C': (diag(R)*A*diag(C))**H *inv(diag(R))*X = diag(C)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(R)*A*diag(C) and B by diag(R)*B (if TRANS='N')
!&gt;    or diag(C)*B (if TRANS = 'T' or 'C').
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;      A = P * L * U,
!&gt;
!&gt;    where P is a permutation matrix, L is a unit lower triangular
!&gt;    matrix, and U is upper triangular.
!&gt;
!&gt;    3. If some U(i,i)=0, so that U is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND). If the reciprocal of the condition number is less
!&gt;    than machine precision, the routine still goes on to solve for X
!&gt;    and compute error bounds as described below.
!&gt;
!&gt;    4. The system of equations is solved for X using the factored form
!&gt;    of A.
!&gt;
!&gt;    5. By default (unless PARAMS(LA_LINRX_ITREF_I) is set to zero),
!&gt;    the routine will use iterative refinement to try to get a small
!&gt;    error and error bounds.  Refinement calculates the residual to at
!&gt;    least twice the working precision.
!&gt;
!&gt;    6. If equilibration was used, the matrix X is premultiplied by
!&gt;    diag(C) (if TRANS = 'N') or diag(R) (if TRANS = 'T' or 'C') so
!&gt;    that it solves the original system before equilibration.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>FACT</i></p>
<pre>!&gt;          FACT is CHARACTER*1
!&gt;     Specifies whether or not the factored form of the matrix A is
!&gt;     supplied on entry, and if not, whether the matrix A should be
!&gt;     equilibrated before it is factored.
!&gt;       = 'F':  On entry, AF and IPIV contain the factored form of A.
!&gt;               If EQUED is not 'N', the matrix A has been
!&gt;               equilibrated with scaling factors given by R and C.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;     Specifies the form of the system of equations:
!&gt;       = 'N':  A * X = B     (No transpose)
!&gt;       = 'T':  A**T * X = B  (Transpose)
!&gt;       = 'C':  A**H * X = B  (Conjugate Transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>KL</i></p>

<pre>!&gt;          KL is INTEGER
!&gt;     The number of subdiagonals within the band of A.  KL &gt;= 0.
!&gt; </pre>
<p><i>KU</i></p>

<pre>!&gt;          KU is INTEGER
!&gt;     The number of superdiagonals within the band of A.  KU &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>AB</i></p>

<pre>!&gt;          AB is COMPLEX*16 array, dimension (LDAB,N)
!&gt;     On entry, the matrix A in band storage, in rows 1 to KL+KU+1.
!&gt;     The j-th column of A is stored in the j-th column of the
!&gt;     array AB as follows:
!&gt;     AB(KU+1+i-j,j) = A(i,j) for max(1,j-KU)&lt;=i&lt;=min(N,j+kl)
!&gt;
!&gt;     If FACT = 'F' and EQUED is not 'N', then AB must have been
!&gt;     equilibrated by the scaling factors in R and/or C.  AB is not
!&gt;     modified if FACT = 'F' or 'N', or if FACT = 'E' and
!&gt;     EQUED = 'N' on exit.
!&gt;
!&gt;     On exit, if EQUED .ne. 'N', A is scaled as follows:
!&gt;     EQUED = 'R':  A := diag(R) * A
!&gt;     EQUED = 'C':  A := A * diag(C)
!&gt;     EQUED = 'B':  A := diag(R) * A * diag(C).
!&gt; </pre>
<p><i>LDAB</i></p>

<pre>!&gt;          LDAB is INTEGER
!&gt;     The leading dimension of the array AB.  LDAB &gt;= KL+KU+1.
!&gt; </pre>
<p><i>AFB</i></p>

<pre>!&gt;          AFB is COMPLEX*16 array, dimension (LDAFB,N)
!&gt;     If FACT = 'F', then AFB is an input argument and on entry
!&gt;     contains details of the LU factorization of the band matrix
!&gt;     A, as computed by ZGBTRF.  U is stored as an upper triangular
!&gt;     band matrix with KL+KU superdiagonals in rows 1 to KL+KU+1,
!&gt;     and the multipliers used during the factorization are stored
!&gt;     in rows KL+KU+2 to 2*KL+KU+1.  If EQUED .ne. 'N', then AFB is
!&gt;     the factored form of the equilibrated matrix A.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then AF is an output argument and on exit
!&gt;     returns the factors L and U from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A (see the description of A for
!&gt;     the form of the equilibrated matrix).
!&gt; </pre>
<p><i>LDAFB</i></p>

<pre>!&gt;          LDAFB is INTEGER
!&gt;     The leading dimension of the array AFB.  LDAFB &gt;= 2*KL+KU+1.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     as computed by ZGETRF; row i of the matrix was interchanged
!&gt;     with row IPIV(i).
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the original matrix A.
!&gt;
!&gt;     If FACT = 'E', then IPIV is an output argument and on exit
!&gt;     contains the pivot indices from the factorization A = P*L*U
!&gt;     of the equilibrated matrix A.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'R':  Row equilibration, i.e., A has been premultiplied by
!&gt;               diag(R).
!&gt;       = 'C':  Column equilibration, i.e., A has been postmultiplied
!&gt;               by diag(C).
!&gt;       = 'B':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(R) * A * diag(C).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>R</i></p>

<pre>!&gt;          R is DOUBLE PRECISION array, dimension (N)
!&gt;     The row scale factors for A.  If EQUED = 'R' or 'B', A is
!&gt;     multiplied on the left by diag(R); if EQUED = 'N' or 'C', R
!&gt;     is not accessed.  R is an input argument if FACT = 'F';
!&gt;     otherwise, R is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'R' or 'B', each element of R must be positive.
!&gt;     If R is output, each element of R is a power of the radix.
!&gt;     If R is input, each element of R should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The column scale factors for A.  If EQUED = 'C' or 'B', A is
!&gt;     multiplied on the right by diag(C); if EQUED = 'N' or 'R', C
!&gt;     is not accessed.  C is an input argument if FACT = 'F';
!&gt;     otherwise, C is an output argument.  If FACT = 'F' and
!&gt;     EQUED = 'C' or 'B', each element of C must be positive.
!&gt;     If C is output, each element of C is a power of the radix.
!&gt;     If C is input, each element of C should be a power of the radix
!&gt;     to ensure a reliable solution and error estimates. Scaling by
!&gt;     powers of the radix does not cause rounding errors unless the
!&gt;     result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if TRANS = 'N' and EQUED = 'R' or 'B', B is overwritten by
!&gt;        diag(R)*B;
!&gt;     if TRANS = 'T' or 'C' and EQUED = 'C' or 'B', B is
!&gt;        overwritten by diag(C)*B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit
!&gt;     if EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(C))*X if TRANS = 'N' and EQUED = 'C' or 'B', or
!&gt;     inv(diag(R))*X if TRANS = 'T' or 'C' and EQUED = 'R' or 'B'.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;     The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>RCOND</i></p>

<pre>!&gt;          RCOND is DOUBLE PRECISION
!&gt;     Reciprocal scaled condition number.  This is an estimate of the
!&gt;     reciprocal Skeel condition number of the matrix A after
!&gt;     equilibration (if done).  If this is less than the machine
!&gt;     precision (in particular, if it is zero), the matrix is singular
!&gt;     to working precision.  Note that the error may still be small even
!&gt;     if this number is very small and the matrix appears ill-
!&gt;     conditioned.
!&gt; </pre>
<p><i>RPVGRW</i></p>

<pre>!&gt;          RPVGRW is DOUBLE PRECISION
!&gt;     Reciprocal pivot growth.  On exit, this contains the reciprocal
!&gt;     pivot growth factor norm(A)/norm(U). The 
!&gt;     norm is used.  If this is much less than 1, then the stability of
!&gt;     the LU factorization of the (equilibrated) matrix A could be poor.
!&gt;     This also means that the solution X, estimated condition numbers,
!&gt;     and error bounds could be unreliable. If factorization fails with
!&gt;     0&lt;INFO&lt;=N, then this contains the reciprocal pivot growth factor
!&gt;     for the leading INFO columns of A.  In ZGESVX, this quantity is
!&gt;     returned in RWORK(1).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     Componentwise relative backward error.  This is the
!&gt;     componentwise relative backward error of each solution vector X(j)
!&gt;     (i.e., the smallest relative change in any element of A or B that
!&gt;     makes X(j) an exact solution).
!&gt; </pre>
<p><i>N_ERR_BNDS</i></p>

<pre>!&gt;          N_ERR_BNDS is INTEGER
!&gt;     Number of error bounds to return for each right hand side
!&gt;     and each type (normwise or componentwise).  See ERR_BNDS_NORM and
!&gt;     ERR_BNDS_COMP below.
!&gt; </pre>
<p><i>ERR_BNDS_NORM</i></p>

<pre>!&gt;          ERR_BNDS_NORM is DOUBLE PRECISION array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     normwise relative error, which is defined as follows:
!&gt;
!&gt;     Normwise relative error in the ith solution vector:
!&gt;             max_j (abs(XTRUE(j,i) - X(j,i)))
!&gt;            ------------------------------
!&gt;                  max_j abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the type of error information as described
!&gt;     below. There currently are up to three pieces of information
!&gt;     returned.
!&gt;
!&gt;     The first index in ERR_BNDS_NORM(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_NORM(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated normwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * dlamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*A, where S scales each row by a power of the
!&gt;              radix so all absolute row sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>ERR_BNDS_COMP</i></p>

<pre>!&gt;          ERR_BNDS_COMP is DOUBLE PRECISION array, dimension (NRHS, N_ERR_BNDS)
!&gt;     For each right-hand side, this array contains information about
!&gt;     various error bounds and condition numbers corresponding to the
!&gt;     componentwise relative error, which is defined as follows:
!&gt;
!&gt;     Componentwise relative error in the ith solution vector:
!&gt;                    abs(XTRUE(j,i) - X(j,i))
!&gt;             max_j ----------------------
!&gt;                         abs(X(j,i))
!&gt;
!&gt;     The array is indexed by the right-hand side i (on which the
!&gt;     componentwise relative error depends), and the type of error
!&gt;     information as described below. There currently are up to three
!&gt;     pieces of information returned for each right-hand side. If
!&gt;     componentwise accuracy is not requested (PARAMS(3) = 0.0), then
!&gt;     ERR_BNDS_COMP is not accessed.  If N_ERR_BNDS &lt; 3, then at most
!&gt;     the first (:,N_ERR_BNDS) entries are returned.
!&gt;
!&gt;     The first index in ERR_BNDS_COMP(i,:) corresponds to the ith
!&gt;     right-hand side.
!&gt;
!&gt;     The second index in ERR_BNDS_COMP(:,err) contains the following
!&gt;     three fields:
!&gt;     err = 1  boolean. Trust the answer if the
!&gt;              reciprocal condition number is less than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon').
!&gt;
!&gt;     err = 2  error bound: The estimated forward error,
!&gt;              almost certainly within a factor of 10 of the true error
!&gt;              so long as the next entry is greater than the threshold
!&gt;              sqrt(n) * dlamch('Epsilon'). This error bound should only
!&gt;              be trusted if the previous boolean is true.
!&gt;
!&gt;     err = 3  Reciprocal condition number: Estimated componentwise
!&gt;              reciprocal condition number.  Compared with the threshold
!&gt;              sqrt(n) * dlamch('Epsilon') to determine if the error
!&gt;              estimate is . These reciprocal condition
!&gt;              numbers are 1 / (norm(Z^{-1},inf) * norm(Z,inf)) for some
!&gt;              appropriately scaled matrix Z.
!&gt;              Let Z = S*(A*diag(x)), where x is the solution for the
!&gt;              current right-hand side and S scales each row of
!&gt;              A*diag(x) by a power of the radix so all absolute row
!&gt;              sums of Z are approximately 1.
!&gt;
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>NPARAMS</i></p>

<pre>!&gt;          NPARAMS is INTEGER
!&gt;     Specifies the number of parameters set in PARAMS.  If &lt;= 0, the
!&gt;     PARAMS array is never referenced and default values are used.
!&gt; </pre>
<p><i>PARAMS</i></p>

<pre>!&gt;          PARAMS is DOUBLE PRECISION array, dimension NPARAMS
!&gt;     Specifies algorithm parameters.  If an entry is &lt; 0.0, then
!&gt;     that entry will be filled with default value used for that
!&gt;     parameter.  Only positions up to NPARAMS are accessed; defaults
!&gt;     are used for higher-numbered parameters.
!&gt;
!&gt;       PARAMS(LA_LINRX_ITREF_I = 1) : Whether to perform iterative
!&gt;            refinement or not.
!&gt;         Default: 1.0D+0
!&gt;            = 0.0:  No refinement is performed, and no error bounds are
!&gt;                    computed.
!&gt;            = 1.0:  Use the extra-precise refinement algorithm.
!&gt;              (other values are reserved for future use)
!&gt;
!&gt;       PARAMS(LA_LINRX_ITHRESH_I = 2) : Maximum number of residual
!&gt;            computations allowed for refinement.
!&gt;         Default: 10
!&gt;         Aggressive: Set to 100 to permit convergence using approximate
!&gt;                     factorizations or factorizations other than LU. If
!&gt;                     the factorization uses a technique other than
!&gt;                     Gaussian elimination, the guarantees in
!&gt;                     err_bnds_norm and err_bnds_comp may no longer be
!&gt;                     trustworthy.
!&gt;
!&gt;       PARAMS(LA_LINRX_CWISE_I = 3) : Flag determining if the code
!&gt;            will attempt to find a solution with small componentwise
!&gt;            relative error in the double-precision algorithm.  Positive
!&gt;            is true, 0.0 is false.
!&gt;         Default: 1.0 (attempt componentwise convergence)
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (2*N)
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit. The solution to every right-hand side is
!&gt;         guaranteed.
!&gt;       &lt; 0:  If INFO = -i, the i-th argument had an illegal value
!&gt;       &gt; 0 and &lt;= N:  U(INFO,INFO) is exactly zero.  The factorization
!&gt;         has been completed, but the factor U is exactly singular, so
!&gt;         the solution and error bounds could not be computed. RCOND = 0
!&gt;         is returned.
!&gt;       = N+J: The solution corresponding to the Jth right-hand side is
!&gt;         not guaranteed. The solutions corresponding to other right-
!&gt;         hand sides K with K &gt; J may not be guaranteed as well, but
!&gt;         only the first such right-hand side is reported. If a small
!&gt;         componentwise error is not requested (PARAMS(3) = 0.0) then
!&gt;         the Jth right-hand side is the first with a normwise error
!&gt;         bound that is not guaranteed (the smallest J such
!&gt;         that ERR_BNDS_NORM(J,1) = 0.0). By default (PARAMS(3) = 1.0)
!&gt;         the Jth right-hand side is the first with either a normwise or
!&gt;         componentwise error bound that is not guaranteed (the smallest
!&gt;         J such that either ERR_BNDS_NORM(J,1) = 0.0 or
!&gt;         ERR_BNDS_COMP(J,1) = 0.0). See the definition of
!&gt;         ERR_BNDS_NORM(:,1) and ERR_BNDS_COMP(:,1). To get information
!&gt;         about all of the right-hand sides check ERR_BNDS_NORM or
!&gt;         ERR_BNDS_COMP.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
