---
title: "ptrfs(3)"
name: "ptrfs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptrfs/"
description: "ptrfs – ptrfs: iterative refinement"
---

<p>ptrfs – ptrfs: iterative refinement</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cptrfs (uplo, n, nrhs, d, e, df, ef, b, ldb, x, ldx, ferr, berr, work, rwork, info) CPTRFS subroutine dptrfs (n, nrhs, d, e, df, ef, b, ldb, x, ldx, ferr, berr, work, info) DPTRFS subroutine sptrfs (n, nrhs, d, e, df, ef, b, ldb, x, ldx, ferr, berr, work, info) SPTRFS subroutine zptrfs (uplo, n, nrhs, d, e, df, ef, b, ldb, x, ldx, ferr, berr, work, rwork, info) ZPTRFS</p> <h2>Function Documentation</h2> <h3>subroutine cptrfs (character uplo, integer n, integer nrhs, real, dimension( * ) d, complex, dimension( * ) e, real, dimension( * ) df, complex, dimension( * ) ef, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldx, * ) x, integer ldx, real, dimension( * ) ferr, real, dimension( * ) berr, complex, dimension( * ) work, real, dimension( * ) rwork, integer info)</h3>
<p><b>CPTRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is Hermitian positive definite
!&gt; and tridiagonal, and provides error bounds and backward error
!&gt; estimates for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the superdiagonal or the subdiagonal of the
!&gt;          tridiagonal matrix A is stored and the form of the
!&gt;          factorization:
!&gt;          = 'U':  E is the superdiagonal of A, and A = U**H*D*U;
!&gt;          = 'L':  E is the subdiagonal of A, and A = L*D*L**H.
!&gt;          (The two forms are equivalent if A is real.)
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
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n real diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix A
!&gt;          (see UPLO).
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from
!&gt;          the factorization computed by CPTTRF.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal
!&gt;          factor U or L from the factorization computed by CPTTRF
!&gt;          (see UPLO).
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
!&gt;          On entry, the solution matrix X, as computed by CPTTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (N)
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

<p>NAG Ltd.</p> <h3>subroutine dptrfs (integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) df, double precision, dimension( * ) ef, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, double precision, dimension( * ) work, integer info)</h3>
<p><b>DPTRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric positive definite
!&gt; and tridiagonal, and provides error bounds and backward error
!&gt; estimates for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization computed by DPTTRF.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the unit bidiagonal factor
!&gt;          L from the factorization computed by DPTTRF.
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
!&gt;          On entry, the solution matrix X, as computed by DPTTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (2*N)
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

<p>NAG Ltd.</p> <h3>subroutine sptrfs (integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) df, real, dimension( * ) ef, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldx, * ) x, integer ldx, real, dimension( * ) ferr, real, dimension( * ) berr, real, dimension( * ) work, integer info)</h3>
<p><b>SPTRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is symmetric positive definite
!&gt; and tridiagonal, and provides error bounds and backward error
!&gt; estimates for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is REAL array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from the
!&gt;          factorization computed by SPTTRF.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is REAL array, dimension (N-1)
!&gt;          The (n-1) subdiagonal elements of the unit bidiagonal factor
!&gt;          L from the factorization computed by SPTTRF.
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
!&gt;          On entry, the solution matrix X, as computed by SPTTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is REAL array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is REAL array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (2*N)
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

<p>NAG Ltd.</p> <h3>subroutine zptrfs (character uplo, integer n, integer nrhs, double precision, dimension( * ) d, complex*16, dimension( * ) e, double precision, dimension( * ) df, complex*16, dimension( * ) ef, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldx, * ) x, integer ldx, double precision, dimension( * ) ferr, double precision, dimension( * ) berr, complex*16, dimension( * ) work, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZPTRFS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTRFS improves the computed solution to a system of linear
!&gt; equations when the coefficient matrix is Hermitian positive definite
!&gt; and tridiagonal, and provides error bounds and backward error
!&gt; estimates for the solution.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the superdiagonal or the subdiagonal of the
!&gt;          tridiagonal matrix A is stored and the form of the
!&gt;          factorization:
!&gt;          = 'U':  E is the superdiagonal of A, and A = U**H*D*U;
!&gt;          = 'L':  E is the subdiagonal of A, and A = L*D*L**H.
!&gt;          (The two forms are equivalent if A is real.)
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
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n real diagonal elements of the tridiagonal matrix A.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the tridiagonal matrix A
!&gt;          (see UPLO).
!&gt; </pre>
<p><i>DF</i></p>

<pre>!&gt;          DF is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the diagonal matrix D from
!&gt;          the factorization computed by ZPTTRF.
!&gt; </pre>
<p><i>EF</i></p>

<pre>!&gt;          EF is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) off-diagonal elements of the unit bidiagonal
!&gt;          factor U or L from the factorization computed by ZPTTRF
!&gt;          (see UPLO).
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
!&gt;          On entry, the solution matrix X, as computed by ZPTTRS.
!&gt;          On exit, the improved solution matrix X.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of the array X.  LDX &gt;= max(1,N).
!&gt; </pre>
<p><i>FERR</i></p>

<pre>!&gt;          FERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The forward error bound for each solution vector
!&gt;          X(j) (the j-th column of the solution matrix X).
!&gt;          If XTRUE is the true solution corresponding to X(j), FERR(j)
!&gt;          is an estimated upper bound for the magnitude of the largest
!&gt;          element in (X(j) - XTRUE) divided by the magnitude of the
!&gt;          largest element in X(j).
!&gt; </pre>
<p><i>BERR</i></p>

<pre>!&gt;          BERR is DOUBLE PRECISION array, dimension (NRHS)
!&gt;          The componentwise relative backward error of each solution
!&gt;          vector X(j) (i.e., the smallest relative change in
!&gt;          any element of A or B that makes X(j) an exact solution).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (N)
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
