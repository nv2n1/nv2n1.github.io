---
title: "posv_mixed(3)"
name: "posv_mixed"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posv_mixed/"
description: "posv_mixed – posv: factor and solve, mixed precision"
---

<p>posv_mixed – posv: factor and solve, mixed precision</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dsposv (uplo, n, nrhs, a, lda, b, ldb, x, ldx, work, swork, iter, info) DSPOSV computes the solution to system of linear equations A * X = B for PO matrices subroutine zcposv (uplo, n, nrhs, a, lda, b, ldb, x, ldx, work, swork, rwork, iter, info) ZCPOSV computes the solution to system of linear equations A * X = B for PO matrices</p> <h2>Function Documentation</h2> <h3>subroutine dsposv (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( n, * ) work, real, dimension( * ) swork, integer iter, integer info)</h3>
<p><b> DSPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPOSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; DSPOSV first attempts to factorize the matrix in SINGLE PRECISION
!&gt; and use this factorization within an iterative refinement procedure
!&gt; to produce a solution with DOUBLE PRECISION normwise backward error
!&gt; quality (see below). If the approach fails the method switches to a
!&gt; DOUBLE PRECISION factorization and solve.
!&gt;
!&gt; The iterative refinement is not going to be a winning strategy if
!&gt; the ratio SINGLE PRECISION performance over DOUBLE PRECISION
!&gt; performance is too small. A reasonable strategy should take the
!&gt; number of right-hand sides and the size of the matrix into account.
!&gt; This might be done with a call to ILAENV in the future. Up to now, we
!&gt; always try iterative refinement.
!&gt;
!&gt; The iterative refinement process is stopped if
!&gt;     ITER &gt; ITERMAX
!&gt; or for all the RHS we have:
!&gt;     RNRM &lt; SQRT(N)*XNRM*ANRM*EPS*BWDMAX
!&gt; where
!&gt;     o ITER is the number of the current iteration in the iterative
!&gt;       refinement process
!&gt;     o RNRM is the infinity-norm of the residual
!&gt;     o XNRM is the infinity-norm of the solution
!&gt;     o ANRM is the infinity-operator-norm of the matrix A
!&gt;     o EPS is the machine epsilon returned by DLAMCH('Epsilon')
!&gt; The value ITERMAX and BWDMAX are fixed to 30 and 1.0D+00
!&gt; respectively.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array,
!&gt;          dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;          On exit, if iterative refinement has been successfully used
!&gt;          (INFO = 0 and ITER &gt;= 0, see description below), then A is
!&gt;          unchanged, if double precision factorization has been used
!&gt;          (INFO = 0 and ITER &lt; 0, see description below), then the
!&gt;          array A contains the factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          If INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (N,NRHS)
!&gt;          This array is used to hold the residual vectors.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is REAL array, dimension (N*(N+NRHS))
!&gt;          This array is used to use the single precision matrix and the
!&gt;          right-hand sides or solutions in single precision.
!&gt; </pre>
<p><i>ITER</i></p>

<pre>!&gt;          ITER is INTEGER
!&gt;          &lt; 0: iterative refinement has failed, double precision
!&gt;               factorization has been performed
!&gt;               -1 : the routine fell back to full precision for
!&gt;                    implementation- or machine-specific reasons
!&gt;               -2 : narrowing the precision induced an overflow,
!&gt;                    the routine fell back to full precision
!&gt;               -3 : failure of SPOTRF
!&gt;               -31: stop the iterative refinement after the 30th
!&gt;                    iterations
!&gt;          &gt; 0: iterative refinement has been successfully used.
!&gt;               Returns the number of iterations
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of (DOUBLE PRECISION) A is not positive, so the
!&gt;                factorization could not be completed, and the solution
!&gt;                has not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zcposv (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, complex*16, dimension( n, * ) work, complex, dimension( * ) swork, double precision, dimension( * ) rwork, integer iter, integer info)</h3>
<p><b> ZCPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZCPOSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; ZCPOSV first attempts to factorize the matrix in COMPLEX and use this
!&gt; factorization within an iterative refinement procedure to produce a
!&gt; solution with COMPLEX*16 normwise backward error quality (see below).
!&gt; If the approach fails the method switches to a COMPLEX*16
!&gt; factorization and solve.
!&gt;
!&gt; The iterative refinement is not going to be a winning strategy if
!&gt; the ratio COMPLEX performance over COMPLEX*16 performance is too
!&gt; small. A reasonable strategy should take the number of right-hand
!&gt; sides and the size of the matrix into account. This might be done
!&gt; with a call to ILAENV in the future. Up to now, we always try
!&gt; iterative refinement.
!&gt;
!&gt; The iterative refinement process is stopped if
!&gt;     ITER &gt; ITERMAX
!&gt; or for all the RHS we have:
!&gt;     RNRM &lt; SQRT(N)*XNRM*ANRM*EPS*BWDMAX
!&gt; where
!&gt;     o ITER is the number of the current iteration in the iterative
!&gt;       refinement process
!&gt;     o RNRM is the infinity-norm of the residual
!&gt;     o XNRM is the infinity-norm of the solution
!&gt;     o ANRM is the infinity-operator-norm of the matrix A
!&gt;     o EPS is the machine epsilon returned by DLAMCH('Epsilon')
!&gt; The value ITERMAX and BWDMAX are fixed to 30 and 1.0D+00
!&gt; respectively.
!&gt; </pre> <p><b>Parameters</b></p>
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
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array,
!&gt;          dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A. If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          Note that the imaginary parts of the diagonal
!&gt;          elements need not be set and are assumed to be zero.
!&gt;
!&gt;          On exit, if iterative refinement has been successfully used
!&gt;          (INFO = 0 and ITER &gt;= 0, see description below), then A is
!&gt;          unchanged, if double precision factorization has been used
!&gt;          (INFO = 0 and ITER &lt; 0, see description below), then the
!&gt;          array A contains the factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt;          If INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N,NRHS)
!&gt;          This array is used to hold the residual vectors.
!&gt; </pre>
<p><i>SWORK</i></p>

<pre>!&gt;          SWORK is COMPLEX array, dimension (N*(N+NRHS))
!&gt;          This array is used to use the single precision matrix and the
!&gt;          right-hand sides or solutions in single precision.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>ITER</i></p>

<pre>!&gt;          ITER is INTEGER
!&gt;          &lt; 0: iterative refinement has failed, COMPLEX*16
!&gt;               factorization has been performed
!&gt;               -1 : the routine fell back to full precision for
!&gt;                    implementation- or machine-specific reasons
!&gt;               -2 : narrowing the precision induced an overflow,
!&gt;                    the routine fell back to full precision
!&gt;               -3 : failure of CPOTRF
!&gt;               -31: stop the iterative refinement after the 30th
!&gt;                    iterations
!&gt;          &gt; 0: iterative refinement has been successfully used.
!&gt;               Returns the number of iterations
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of (COMPLEX*16) A is not positive, so the factorization
!&gt;                could not be completed, and the solution has not been
!&gt;                computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
