---
title: "herfsx(3)"
name: "herfsx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-herfsx/"
description: "herfsx – {he,sy}rfsx: iterative refinement, expert"
---

<p>herfsx – {he,sy}rfsx: iterative refinement, expert</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cherfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) CHERFSX subroutine csyrfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) CSYRFSX subroutine dsyrfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) DSYRFSX subroutine ssyrfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, iwork, info) SSYRFSX subroutine zherfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) ZHERFSX subroutine zsyrfsx (uplo, equed, n, nrhs, a, lda, af, ldaf, ipiv, s, b, ldb, x, ldx, rcond, berr, n_err_bnds, err_bnds_norm, err_bnds_comp, nparams, params, work, rwork, info) ZSYRFSX</p> <h2>Function Documentation</h2> <h3>subroutine cherfsx (character uplo, character equed, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHERFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CHERFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is Hermitian indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**H or A =
!&gt;     L*D*L**H as computed by CHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CHETRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by CHETRS.
!&gt;     On exit, the improved solution matrix X.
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

<p>NAG Ltd.</p> <h3>subroutine csyrfsx (character uplo, character equed, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) s, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CSYRFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    CSYRFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is symmetric indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**T or A =
!&gt;     L*D*L**T as computed by CSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by CSYTRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by CGETRS.
!&gt;     On exit, the improved solution matrix X.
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

<p>NAG Ltd.</p> <h3>subroutine dsyrfsx (character uplo, character equed, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) s, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DSYRFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    DSYRFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is symmetric indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**T or A =
!&gt;     L*D*L**T as computed by DSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by DSYTRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by DGETRS.
!&gt;     On exit, the improved solution matrix X.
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

<p>NAG Ltd.</p> <h3>subroutine ssyrfsx (character uplo, character equed, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, real, dimension( * ) s, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real rcond, real, dimension( * ) berr, integer n_err_bnds, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, integer nparams, real, dimension( * ) params, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SSYRFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    SSYRFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is symmetric indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**T or A =
!&gt;     L*D*L**T as computed by SSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by SSYTRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by SGETRS.
!&gt;     On exit, the improved solution matrix X.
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

<p>NAG Ltd.</p> <h3>subroutine zherfsx (character uplo, character equed, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHERFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZHERFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is Hermitian indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**H or A =
!&gt;     L*D*L**H as computed by ZHETRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZHETRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by ZHETRS.
!&gt;     On exit, the improved solution matrix X.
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

<p>NAG Ltd.</p> <h3>subroutine zsyrfsx (character uplo, character equed, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, double precision, dimension( * ) s, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision rcond, double precision, dimension( * ) berr, integer n_err_bnds, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, integer nparams, double precision, dimension( * ) params, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZSYRFSX</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;    ZSYRFSX improves the computed solution to a system of linear
!&gt;    equations when the coefficient matrix is symmetric indefinite, and
!&gt;    provides error bounds and backward error estimates for the
!&gt;    solution.  In addition to normwise error bound, the code provides
!&gt;    maximum componentwise error bound if possible.  See comments for
!&gt;    ERR_BNDS_NORM and ERR_BNDS_COMP for details of the error bounds.
!&gt;
!&gt;    The original system of linear equations may have been equilibrated
!&gt;    before calling this routine, as described by arguments EQUED and S
!&gt;    below. In this case, the solution and error bounds returned are
!&gt;    for the original unequilibrated system.
!&gt; </pre>

<pre>!&gt;     Some optional parameters are bundled in the PARAMS array.  These
!&gt;     settings determine how refinement is performed, but often the
!&gt;     defaults are acceptable.  If the defaults are acceptable, users
!&gt;     can pass NPARAMS = 0 which prevents the source code from accessing
!&gt;     the PARAMS argument.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;       = 'U':  Upper triangle of A is stored;
!&gt;       = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>EQUED</i></p>

<pre>!&gt;          EQUED is CHARACTER*1
!&gt;     Specifies the form of equilibration that was done to A
!&gt;     before calling this routine. This is needed to compute
!&gt;     the solution and error bounds correctly.
!&gt;       = 'N':  No equilibration
!&gt;       = 'Y':  Both row and column equilibration, i.e., A has been
!&gt;               replaced by diag(S) * A * diag(S).
!&gt;               The right hand side B has been changed accordingly.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;     The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The factored form of the matrix A.  AF contains the block
!&gt;     diagonal matrix D and the multipliers used to obtain the
!&gt;     factor U or L from the factorization A = U*D*U**T or A =
!&gt;     L*D*L**T as computed by ZSYTRF.
!&gt; </pre>
<p><i>LDAF</i></p>

<pre>!&gt;          LDAF is INTEGER
!&gt;     The leading dimension of the array AF.  LDAF &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;     Details of the interchanges and the block structure of D
!&gt;     as determined by ZSYTRF.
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
!&gt;     The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;     On entry, the solution matrix X, as computed by ZGETRS.
!&gt;     On exit, the improved solution matrix X.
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
