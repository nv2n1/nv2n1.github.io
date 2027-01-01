---
title: "ptsv(3)"
name: "ptsv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ptsv/"
description: "ptsv – ptsv: factor and solve"
---

<p>ptsv – ptsv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cptsv (n, nrhs, d, e, b, ldb, info) CPTSV computes the solution to system of linear equations A * X = B for PT matrices subroutine dptsv (n, nrhs, d, e, b, ldb, info) DPTSV computes the solution to system of linear equations A * X = B for PT matrices subroutine sptsv (n, nrhs, d, e, b, ldb, info) SPTSV computes the solution to system of linear equations A * X = B for PT matrices subroutine zptsv (n, nrhs, d, e, b, ldb, info) ZPTSV computes the solution to system of linear equations A * X = B for PT matrices</p> <h2>Function Documentation</h2> <h3>subroutine cptsv (integer n, integer nrhs, real, dimension( * ) d, complex, dimension( * ) e, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CPTSV computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPTSV computes the solution to a complex system of linear equations
!&gt; A*X = B, where A is an N-by-N Hermitian positive definite tridiagonal
!&gt; matrix, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; A is factored as A = L*D*L**H, and the factored form of A is then
!&gt; used to solve the system of equations.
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
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the factorization A = L*D*L**H.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**H factorization of
!&gt;          A.  E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**H*D*U factorization of A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the solution has not been
!&gt;                computed.  The factorization has not been completed
!&gt;                unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dptsv (integer n, integer nrhs, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DPTSV computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPTSV computes the solution to a real system of linear equations
!&gt; A*X = B, where A is an N-by-N symmetric positive definite tridiagonal
!&gt; matrix, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; A is factored as A = L*D*L**T, and the factored form of A is then
!&gt; used to solve the system of equations.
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
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the factorization A = L*D*L**T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**T factorization of
!&gt;          A.  (E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**T*D*U factorization of A.)
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the solution has not been
!&gt;                computed.  The factorization has not been completed
!&gt;                unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sptsv (integer n, integer nrhs, real, dimension( * ) d, real, dimension( * ) e, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SPTSV computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPTSV computes the solution to a real system of linear equations
!&gt; A*X = B, where A is an N-by-N symmetric positive definite tridiagonal
!&gt; matrix, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; A is factored as A = L*D*L**T, and the factored form of A is then
!&gt; used to solve the system of equations.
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
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the factorization A = L*D*L**T.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**T factorization of
!&gt;          A.  (E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**T*D*U factorization of A.)
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the solution has not been
!&gt;                computed.  The factorization has not been completed
!&gt;                unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zptsv (integer n, integer nrhs, double precision, dimension( * ) d, complex*16, dimension( * ) e, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZPTSV computes the solution to system of linear equations A * X = B for PT matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPTSV computes the solution to a complex system of linear equations
!&gt; A*X = B, where A is an N-by-N Hermitian positive definite tridiagonal
!&gt; matrix, and X and B are N-by-NRHS matrices.
!&gt;
!&gt; A is factored as A = L*D*L**H, and the factored form of A is then
!&gt; used to solve the system of equations.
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
!&gt;          On entry, the n diagonal elements of the tridiagonal matrix
!&gt;          A.  On exit, the n diagonal elements of the diagonal matrix
!&gt;          D from the factorization A = L*D*L**H.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, the (n-1) subdiagonal elements of the tridiagonal
!&gt;          matrix A.  On exit, the (n-1) subdiagonal elements of the
!&gt;          unit bidiagonal factor L from the L*D*L**H factorization of
!&gt;          A.  E can also be regarded as the superdiagonal of the unit
!&gt;          bidiagonal factor U from the U**H*D*U factorization of A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the solution has not been
!&gt;                computed.  The factorization has not been completed
!&gt;                unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
