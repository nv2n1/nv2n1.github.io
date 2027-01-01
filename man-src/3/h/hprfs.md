---
title: "hprfs(3)"
name: "hprfs"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hprfs/"
description: "hprfs – {hp,sp}rfs: iterative refinement"
---

<p>hprfs – {hp,sp}rfs: iterative refinement</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, rwork, info) CHPRFS subroutine csprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, rwork, info) CSPRFS subroutine dsprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, iwork, info) DSPRFS subroutine ssprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, iwork, info) SSPRFS subroutine zhprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, rwork, info) ZHPRFS subroutine zsprfs (uplo, n, nrhs, ap, afp, ipiv, b, ldb, x, ldx, ferr, berr, work, rwork, info) ZSPRFS</p> <h2>Function Documentation</h2> <h3>subroutine chprfs (character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( * ) afp, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CHPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is Hermitian indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**H or
!&gt;          A = L*D*L**H as computed by CHPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CHPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by CHPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine csprfs (character uplo, integer n, integer nrhs, complex, dimension( * ) ap, complex, dimension( * ) afp, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CSPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CSPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**T or
!&gt;          A = L*D*L**T as computed by CSPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by CSPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by CSPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsprfs (character uplo, integer n, integer nrhs, double precision, dimension( * ) ap, double precision, dimension( * ) afp, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DSPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is DOUBLE PRECISION array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**T or
!&gt;          A = L*D*L**T as computed by DSPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by DSPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by DSPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssprfs (character uplo, integer n, integer nrhs, real, dimension( * ) ap, real, dimension( * ) afp, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SSPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is REAL array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**T or
!&gt;          A = L*D*L**T as computed by SSPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by SSPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by SSPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhprfs (character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( * ) afp, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZHPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is Hermitian indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**H or
!&gt;          A = L*D*L**H as computed by ZHPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZHPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by ZHPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zsprfs (character uplo, integer n, integer nrhs, complex*16, dimension( * ) ap, complex*16, dimension( * ) afp, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZSPRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZSPRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric indefinite
!&gt; and packed, and provides error bounds and backward error estimates
!&gt; for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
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
!&gt; </pre>
<p><i>AFP</i></p>

<pre>!&gt;          AFP is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;          The factored form of the matrix A.  AFP contains the block
!&gt;          diagonal matrix D and the multipliers used to obtain the
!&gt;          factor U or L from the factorization A = U*D*U**T or
!&gt;          A = L*D*L**T as computed by ZSPTRF, stored as a packed
!&gt;          triangular matrix.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the interchanges and the block structure of D
!&gt;          as determined by ZSPTRF.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          The right hand side matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is COMPLEX*16 array, dimension (LDX,NRHS)
!&gt;          On entry, the solution matrix X, as computed by ZSPTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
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
!&gt; </pre> <p><b>Internal Parameters:</b></p> 

<pre>!&gt;  ITMAX is the maximum number of steps of iterative refinement.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
