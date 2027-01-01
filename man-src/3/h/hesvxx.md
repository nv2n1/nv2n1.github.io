---
title: "hesvxx(3)"
name: "hesvxx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hesvxx/"
description: "hesvxx – {he,sy}svxx: rook (v1, expert)"
---

<p>hesvxx – {he,sy}svxx: rook (v1, expert)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chesvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) CHESVXX computes the solution to system of linear equations A * X = B for HE matrices subroutine csysvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) CSYSVXX computes the solution to system of linear equations A * X = B for SY matrices subroutine dsysvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) DSYSVXX subroutine ssysvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) SSYSVXX subroutine zhesvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) ZHESVXX computes the solution to system of linear equations A * X = B for HE matrices subroutine zsysvxx (fact, uplo, n, nrhs, a, lda, af, ldaf, ipiv, equed, s, b, ldb, x, ldx, rcond, rpvgrw, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) ZSYSVXX computes the solution to system of linear equations A * X = B for SY matrices</p> <h2>Function Documentation</h2> <h3>subroutine chesvxx (character fact, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real rpvgrw, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CHESVXX computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CHESVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a complex system of linear equations A * X = B, where
!&gt;    A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt;    matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. CHESVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    CHESVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    CHESVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what CHESVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is Hermitian and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     The Hermitian matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**H or A = L*D*L**H as computed by CHETRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**H or A = L*D*L**H.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by CHETRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by CHETRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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

<pre>!&gt;          WORK is COMPLEX array, dimension (5*N)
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

<p>NAG Ltd.</p> <h3>subroutine csysvxx (character fact, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real rpvgrw, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b> CSYSVXX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CSYSVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a complex system of linear equations A * X = B, where
!&gt;    A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt;    matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. CSYSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    CSYSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    CSYSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what CSYSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T as computed by CSYTRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by CSYTRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by CSYTRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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

<p>NAG Ltd.</p> <h3>subroutine dsysvxx (character fact, character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) s, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision rpvgrw, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DSYSVXX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DSYSVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a double precision system of linear equations A * X = B, where A
!&gt;    is an N-by-N symmetric matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. DSYSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    DSYSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    DSYSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what DSYSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', double precision scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;     The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T as computed by DSYTRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by DSYTRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by DSYTRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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

<p>NAG Ltd.</p> <h3>subroutine ssysvxx (character fact, character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, real, dimension( * ) s, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real rpvgrw, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SSYSVXX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SSYSVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a real system of linear equations A * X = B, where A
!&gt;    is an N-by-N symmetric matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. SSYSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    SSYSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    SSYSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what SSYSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', real scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;     The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T as computed by SSYTRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by SSYTRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by SSYTRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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

<p>NAG Ltd.</p> <h3>subroutine zhesvxx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision rpvgrw, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZHESVXX computes the solution to system of linear equations A * X = B for HE matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZHESVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a complex*16 system of linear equations A * X = B, where
!&gt;    A is an N-by-N Hermitian matrix and X and B are N-by-NRHS
!&gt;    matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. ZHESVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    ZHESVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    ZHESVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what ZHESVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', double precision scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is Hermitian and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     The Hermitian matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**H or A = L*D*L**H as computed by ZHETRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**H or A = L*D*L**H.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by ZHETRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by ZHETRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (5*N)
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

<p>NAG Ltd.</p> <h3>subroutine zsysvxx (character fact, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, character equed, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision rpvgrw, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b> ZSYSVXX computes the solution to system of linear equations A * X = B for SY matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZSYSVXX uses the diagonal pivoting factorization to compute the
!&gt;    solution to a complex*16 system of linear equations A * X = B, where
!&gt;    A is an N-by-N symmetric matrix and X and B are N-by-NRHS
!&gt;    matrices.
!&gt;
!&gt;    If requested, both normwise and maximum componentwise error bounds
!&gt;    are returned. ZSYSVXX will return a solution with a tiny
!&gt;    guaranteed error (O(eps) where eps is the working machine
!&gt;    precision) unless the matrix is very ill-conditioned, in which
!&gt;    case a warning is returned. Relevant condition numbers also are
!&gt;    calculated and returned.
!&gt;
!&gt;    ZSYSVXX accepts user-provided factorizations and equilibration
!&gt;    factors; see the definitions of the FACT and EQUED options.
!&gt;    Solving with refinement and using a factorization from a previous
!&gt;    ZSYSVXX call will also produce a solution with either O(eps)
!&gt;    errors or warnings, but we cannot make that claim for general
!&gt;    user-provided factorizations and equilibration factors if they
!&gt;    differ from what ZSYSVXX would itself produce.
!&gt; </pre> <p><b>Description:</b></p> 

<pre>!&gt;
!&gt;    The following steps are performed:
!&gt;
!&gt;    1. If FACT = 'E', double precision scaling factors are computed to equilibrate
!&gt;    the system:
!&gt;
!&gt;      diag(S)*A*diag(S)     *inv(diag(S))*X = diag(S)*B
!&gt;
!&gt;    Whether or not the system will be equilibrated depends on the
!&gt;    scaling of the matrix A, but if equilibration is used, A is
!&gt;    overwritten by diag(S)*A*diag(S) and B by diag(S)*B.
!&gt;
!&gt;    2. If FACT = 'N' or 'E', the LU decomposition is used to factor
!&gt;    the matrix A (after equilibration if FACT = 'E') as
!&gt;
!&gt;       A = U * D * U**T,  if UPLO = 'U', or
!&gt;       A = L * D * L**T,  if UPLO = 'L',
!&gt;
!&gt;    where U (or L) is a product of permutation and unit upper (lower)
!&gt;    triangular matrices, and D is symmetric and block diagonal with
!&gt;    1-by-1 and 2-by-2 diagonal blocks.
!&gt;
!&gt;    3. If some D(i,i)=0, so that D is exactly singular, then the
!&gt;    routine returns with INFO = i. Otherwise, the factored form of A
!&gt;    is used to estimate the condition number of the matrix A (see
!&gt;    argument RCOND).  If the reciprocal of the condition number is
!&gt;    less than machine precision, the routine still goes on to solve
!&gt;    for X and compute error bounds as described below.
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
!&gt;    diag(R) so that it solves the original system before
!&gt;    equilibration.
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
!&gt;               equilibrated with scaling factors given by S.
!&gt;               A, AF, and IPIV are not modified.
!&gt;       = 'N':  The matrix A will be copied to AF and factored.
!&gt;       = 'E':  The matrix A will be equilibrated if necessary, then
!&gt;               copied to AF and factored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The number of linear equations, i.e., the order of the
!&gt;     matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;     The number of right hand sides, i.e., the number of columns
!&gt;     of the matrices B and X.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     The symmetric matrix A.  If UPLO = 'U', the leading N-by-N
!&gt;     upper triangular part of A contains the upper triangular
!&gt;     part of the matrix A, and the strictly lower triangular
!&gt;     part of A is not referenced.  If UPLO = 'L', the leading
!&gt;     N-by-N lower triangular part of A contains the lower
!&gt;     triangular part of the matrix A, and the strictly upper
!&gt;     triangular part of A is not referenced.
!&gt;
!&gt;     On exit, if FACT = 'E' and EQUED = 'Y', A is overwritten by
!&gt;     diag(S)*A*diag(S).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     If FACT = 'F', then AF is an input argument and on entry
!&gt;     contains the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T as computed by ZSYTRF.
!&gt;
!&gt;     If FACT = 'N', then AF is an output argument and on exit
!&gt;     returns the block diagonal matrix D and the multipliers
!&gt;     used to obtain the factor U or L from the factorization A =
!&gt;     U*D*U**T or A = L*D*L**T.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     If FACT = 'F', then IPIV is an input argument and on entry
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by ZSYTRF.  If IPIV(k) &gt; 0,
!&gt;     then rows and columns k and IPIV(k) were interchanged and
!&gt;     D(k,k) is a 1-by-1 diagonal block.  If UPLO = 'U' and
!&gt;     IPIV(k) = IPIV(k-1) &lt; 0, then rows and columns k-1 and
!&gt;     -IPIV(k) were interchanged and D(k-1:k,k-1:k) is a 2-by-2
!&gt;     diagonal block.  If UPLO = 'L' and IPIV(k) = IPIV(k+1) &lt; 0,
!&gt;     then rows and columns k+1 and -IPIV(k) were interchanged
!&gt;     and D(k:k+1,k:k+1) is a 2-by-2 diagonal block.
!&gt;
!&gt;     If FACT = 'N', then IPIV is an output argument and on exit
!&gt;     contains details of the interchanges and the block
!&gt;     structure of D, as determined by ZSYTRF.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done.
!&gt;       = 'N':  No equilibration (always true if FACT = 'N').
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;     EQUED is an input argument if FACT = 'F'; otherwise, it is an
!&gt;     output argument.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (N)
!&gt;     The scale factors for A.  If EQUED = 'Y', A is multiplied on
!&gt;     the left and right by diag(S).  S is an input argument if FACT =
!&gt;     'F'; otherwise, S is an output argument.  If FACT = 'F' and EQUED
!&gt;     = 'Y', each element of S must be positive.  If S is output, each
!&gt;     element of S is a power of the radix. If S is input, each element
!&gt;     of S should be a power of the radix to ensure a reliable solution
!&gt;     and error estimates. Scaling by powers of the radix does not cause
!&gt;     rounding errors unless the result underflows or overflows.
!&gt;     Rounding errors during scaling lead to refining with a matrix that
!&gt;     is not equivalent to the input matrix, producing error estimates
!&gt;     that may not be reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;     On entry, the N-by-NRHS right hand side matrix B.
!&gt;     On exit,
!&gt;     if EQUED = 'N', B is not modified;
!&gt;     if EQUED = 'Y', B is overwritten by diag(S)*B;
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;     If INFO = 0, the N-by-NRHS solution matrix X to the original
!&gt;     system of equations.  Note that A and B are modified on exit if
!&gt;     EQUED .ne. 'N', and the solution to the equilibrated system is
!&gt;     inv(diag(S))*X.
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
!&gt;     for the leading INFO columns of A.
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
