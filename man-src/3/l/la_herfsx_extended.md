---
title: "la_herfsx_extended(3)"
name: "la_herfsx_extended"
section: "3"
letter: "l"
url: "/docs/linux/man/3-la_herfsx_extended/"
description: "la_herfsx_extended – la_herfsx_extended: step in herfsx"
---

<p>la_herfsx_extended – la_herfsx_extended: step in herfsx</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cla_herfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) CLA_HERFSX_EXTENDED improves the computed solution to a system of linear equations for Hermitian indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution. subroutine cla_syrfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) CLA_SYRFSX_EXTENDED improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution. subroutine dla_syrfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) DLA_SYRFSX_EXTENDED improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution. subroutine sla_syrfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) SLA_SYRFSX_EXTENDED improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution. subroutine zla_herfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) ZLA_HERFSX_EXTENDED improves the computed solution to a system of linear equations for Hermitian indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution. subroutine zla_syrfsx_extended (prec_type, uplo, n, nrhs, a, lda, af, ldaf, ipiv, colequ, c, b, ldb, y, ldy, berr_out, n_norms, err_bnds_norm, err_bnds_comp, res, ayb, dy, y_tail, rcond, ithresh, rthresh, dz_ub, ignore_cwise, info) ZLA_SYRFSX_EXTENDED improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p> <h2>Function Documentation</h2> <h3>subroutine cla_herfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, real, dimension( * ) c, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldy, * ) y, integer ldy, real, dimension( * ) berr_out, integer n_norms, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, complex, dimension( * ) res, real, dimension( * ) ayb, complex, dimension( * ) dy, complex, dimension( * ) y_tail, real rcond, integer ithresh, real rthresh, real dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>CLA_HERFSX_EXTENDED</b> improves the computed solution to a system of linear equations for Hermitian indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_HERFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by CHERFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CHETRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by CHETRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is REAL array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by CLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is REAL array, dimension (N)
!&gt;     Workspace.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is REAL
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is REAL
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to CLA_HERFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine cla_syrfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, real, dimension( * ) c, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldy, * ) y, integer ldy, real, dimension( * ) berr_out, integer n_norms, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, complex, dimension( * ) res, real, dimension( * ) ayb, complex, dimension( * ) dy, complex, dimension( * ) y_tail, real rcond, integer ithresh, real rthresh, real dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>CLA_SYRFSX_EXTENDED</b> improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLA_SYRFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by CSYRFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by CSYTRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by CSYTRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is REAL array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by CLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is REAL array, dimension (N)
!&gt;     Workspace.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is COMPLEX array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is REAL
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is REAL
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to CLA_SYRFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dla_syrfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, double precision, dimension( * ) c, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldy, * ) y, integer ldy, double precision, dimension( * ) berr_out, integer n_norms, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, double precision, dimension( * ) res, double precision, dimension( * ) ayb, double precision, dimension( * ) dy, double precision, dimension( * ) y_tail, double precision rcond, integer ithresh, double precision rthresh, double precision dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>DLA_SYRFSX_EXTENDED</b> improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; DLA_SYRFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by DSYRFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is DOUBLE PRECISION array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by DSYTRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is DOUBLE PRECISION array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by DSYTRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by DLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace. This can be the same workspace passed for Y_TAIL.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is DOUBLE PRECISION
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is DOUBLE PRECISION
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to DLA_SYRFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sla_syrfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, real, dimension( * ) c, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldy, * ) y, integer ldy, real, dimension( * ) berr_out, integer n_norms, real, dimension( nrhs, * ) err_bnds_norm, real, dimension( nrhs, * ) err_bnds_comp, real, dimension( * ) res, real, dimension( * ) ayb, real, dimension( * ) dy, real, dimension( * ) y_tail, real rcond, integer ithresh, real rthresh, real dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>SLA_SYRFSX_EXTENDED</b> improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;
!&gt; SLA_SYRFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by SSYRFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is REAL array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by SSYTRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is REAL array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is REAL array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by SSYTRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is REAL array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by SLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is REAL array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is REAL array, dimension (N)
!&gt;     Workspace. This can be the same workspace passed for Y_TAIL.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is REAL array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is REAL array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is REAL
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is REAL
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to SLA_SYRFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zla_herfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, double precision, dimension( * ) c, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldy, * ) y, integer ldy, double precision, dimension( * ) berr_out, integer n_norms, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, complex*16, dimension( * ) res, double precision, dimension( * ) ayb, complex*16, dimension( * ) dy, complex*16, dimension( * ) y_tail, double precision rcond, integer ithresh, double precision rthresh, double precision dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>ZLA_HERFSX_EXTENDED</b> improves the computed solution to a system of linear equations for Hermitian indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_HERFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by ZHERFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZHETRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by ZHETRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by ZLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is DOUBLE PRECISION
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is DOUBLE PRECISION
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to ZLA_HERFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zla_syrfsx_extended (integer prec_type, character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldaf, * ) af, integer ldaf, integer, dimension( * ) ipiv, logical colequ, double precision, dimension( * ) c, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldy, * ) y, integer ldy, double precision, dimension( * ) berr_out, integer n_norms, double precision, dimension( nrhs, * ) err_bnds_norm, double precision, dimension( nrhs, * ) err_bnds_comp, complex*16, dimension( * ) res, double precision, dimension( * ) ayb, complex*16, dimension( * ) dy, complex*16, dimension( * ) y_tail, double precision rcond, integer ithresh, double precision rthresh, double precision dz_ub, logical ignore_cwise, integer info)</h3>
<p><b>ZLA_SYRFSX_EXTENDED</b> improves the computed solution to a system of linear equations for symmetric indefinite matrices by performing extra-precise iterative refinement and provides error bounds and backward error estimates for the solution.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLA_SYRFSX_EXTENDED improves the computed solution to a system of
!&gt; linear equations by performing extra-precise iterative refinement
!&gt; and provides error bounds and backward error estimates for the solution.
!&gt; This subroutine is called by ZSYRFSX to perform iterative refinement.
!&gt; In addition to normwise error bound, the code provides maximum
!&gt; componentwise error bound if possible. See comments for ERR_BNDS_NORM
!&gt; and ERR_BNDS_COMP for details of the error bounds. Note that this
!&gt; subroutine is only responsible for setting the second fields of
!&gt; ERR_BNDS_NORM and ERR_BNDS_COMP.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>PREC_TYPE</i></p>
<pre>!&gt;          PREC_TYPE is INTEGER
!&gt;     Specifies the intermediate precision to be used in refinement.
!&gt;     The value is defined by ILAPREC(P) where P is a CHARACTER and P
!&gt;          = 'S':  Single
!&gt;          = 'D':  Double
!&gt;          = 'I':  Indigenous
!&gt;          = 'X' or 'E':  Extra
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
!&gt;     The number of right-hand-sides, i.e., the number of columns of the
!&gt;     matrix B.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;     On entry, the N-by-N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;     The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>AF</i></p>

<pre>!&gt;          AF is COMPLEX*16 array, dimension (LDAF,N)
!&gt;     The block diagonal matrix D and the multipliers used to
!&gt;     obtain the factor U or L as computed by ZSYTRF.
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
<p><i>COLEQU</i></p>

<pre>!&gt;          COLEQU is LOGICAL
!&gt;     If .TRUE. then column equilibration was done to A before calling
!&gt;     this routine. This is needed to compute the solution and error
!&gt;     bounds correctly.
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is DOUBLE PRECISION array, dimension (N)
!&gt;     The column scale factors for A. If COLEQU = .FALSE., C
!&gt;     is not accessed. If C is input, each element of C should be a power
!&gt;     of the radix to ensure a reliable solution and error estimates.
!&gt;     Scaling by powers of the radix does not cause rounding errors unless
!&gt;     the result underflows or overflows. Rounding errors during scaling
!&gt;     lead to refining with a matrix that is not equivalent to the
!&gt;     input matrix, producing error estimates that may not be
!&gt;     reliable.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;     The right-hand-side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;     The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>Y</i></p>

<pre>!&gt;          Y is COMPLEX*16 array, dimension (LDY,NRHS)
!&gt;     On entry, the solution matrix X, as computed by ZSYTRS.
!&gt;     On exit, the improved solution matrix Y.
!&gt; </pre>
<p><i>LDY</i></p>

<pre>!&gt;          LDY is INTEGER
!&gt;     The leading dimension of the array Y.  LDY &gt;= max(1,N).
!&gt; </pre>
<p><i>BERR_OUT</i></p>

<pre>!&gt;          BERR_OUT is DOUBLE PRECISION array, dimension (NRHS)
!&gt;     On exit, BERR_OUT(j) contains the componentwise relative backward
!&gt;     error for right-hand-side j from the formula
!&gt;         max(i) ( abs(RES(i)) / ( abs(op(A_s))*abs(Y) + abs(B_s) )(i) )
!&gt;     where abs(Z) is the componentwise absolute value of the matrix
!&gt;     or vector Z. This is computed by ZLA_LIN_BERR.
!&gt; </pre>
<p><i>N_NORMS</i></p>

<pre>!&gt;          N_NORMS is INTEGER
!&gt;     Determines which error bounds to return (see ERR_BNDS_NORM
!&gt;     and ERR_BNDS_COMP).
!&gt;     If N_NORMS &gt;= 1 return normwise error bounds.
!&gt;     If N_NORMS &gt;= 2 return componentwise error bounds.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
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
!&gt;     This subroutine is only responsible for setting the second field
!&gt;     above.
!&gt;     See Lapack Working Note 165 for further details and extra
!&gt;     cautions.
!&gt; </pre>
<p><i>RES</i></p>

<pre>!&gt;          RES is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the intermediate residual.
!&gt; </pre>
<p><i>AYB</i></p>

<pre>!&gt;          AYB is DOUBLE PRECISION array, dimension (N)
!&gt;     Workspace.
!&gt; </pre>
<p><i>DY</i></p>

<pre>!&gt;          DY is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the intermediate solution.
!&gt; </pre>
<p><i>Y_TAIL</i></p>

<pre>!&gt;          Y_TAIL is COMPLEX*16 array, dimension (N)
!&gt;     Workspace to hold the trailing bits of the intermediate solution.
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
<p><i>ITHRESH</i></p>

<pre>!&gt;          ITHRESH is INTEGER
!&gt;     The maximum number of residual computations allowed for
!&gt;     refinement. The default is 10. For 'aggressive' set to 100 to
!&gt;     permit convergence using approximate factorizations or
!&gt;     factorizations other than LU. If the factorization uses a
!&gt;     technique other than Gaussian elimination, the guarantees in
!&gt;     ERR_BNDS_NORM and ERR_BNDS_COMP may no longer be trustworthy.
!&gt; </pre>
<p><i>RTHRESH</i></p>

<pre>!&gt;          RTHRESH is DOUBLE PRECISION
!&gt;     Determines when to stop refinement if the error estimate stops
!&gt;     decreasing. Refinement will stop when the next solution no longer
!&gt;     satisfies norm(dx_{i+1}) &lt; RTHRESH * norm(dx_i) where norm(Z) is
!&gt;     the infinity norm of Z. RTHRESH satisfies 0 &lt; RTHRESH &lt;= 1. The
!&gt;     default value is 0.5. For 'aggressive' set to 0.9 to permit
!&gt;     convergence on extremely ill-conditioned matrices. See LAWN 165
!&gt;     for more details.
!&gt; </pre>
<p><i>DZ_UB</i></p>

<pre>!&gt;          DZ_UB is DOUBLE PRECISION
!&gt;     Determines when to start considering componentwise convergence.
!&gt;     Componentwise convergence is only considered after each component
!&gt;     of the solution Y is stable, which we define as the relative
!&gt;     change in each component being less than DZ_UB. The default value
!&gt;     is 0.25, requiring the first bit to be stable. See LAWN 165 for
!&gt;     more details.
!&gt; </pre>
<p><i>IGNORE_CWISE</i></p>

<pre>!&gt;          IGNORE_CWISE is LOGICAL
!&gt;     If .TRUE. then ignore componentwise convergence. Default value
!&gt;     is .FALSE..
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;       = 0:  Successful exit.
!&gt;       &lt; 0:  if INFO = -i, the ith argument to ZLA_HERFSX_EXTENDED had an illegal
!&gt;             value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
