---
title: "gesv(3)"
name: "gesv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gesv/"
description: "gesv – gesv: factor and solve"
---

<p>gesv – gesv: factor and solve</p>
<p> <br/> - <b> CGESV computes the solution to system of linear equations A * X = B for GE matrices (simple driver) </b></p>
 <h2>SYNOPSIS</h2>
<h3>Functions/Subroutines</h3><pre><code>subroutine cgesv (n, nrhs, a, lda, ipiv, b, ldb, info)
subroutine dgesv (n, nrhs, a, lda, ipiv, b, ldb, info)
subroutine sgesv (n, nrhs, a, lda, ipiv, b, ldb, info)
subroutine zgesv (n, nrhs, a, lda, ipiv, b, ldb, info)</code></pre><h2>Detailed Description</h2>
<p><b> CGESV computes the solution to system of linear equations A * X = B for GE matrices (simple driver) </b></p>
<p><b> ZGESV computes the solution to system of linear equations A * X = B for GE matrices (simple driver) </b></p>

<p><b> SGESV computes the solution to system of linear equations A * X = B for GE matrices</b> (simple driver)</p>

<p><b> DGESV computes the solution to system of linear equations A * X = B for GE matrices</b></p> <h2>Function/Subroutine Documentation</h2> <h3>subroutine cgesv (integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGESV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as
!&gt;    A = P * L * U,
!&gt; where P is a permutation matrix, L is unit lower triangular, and U is
!&gt; upper triangular.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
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

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the N-by-N coefficient matrix A.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS matrix of right hand side matrix B.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgesv (integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGESV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as
!&gt;    A = P * L * U,
!&gt; where P is a permutation matrix, L is unit lower triangular, and U is
!&gt; upper triangular.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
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

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the N-by-N coefficient matrix A.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS matrix of right hand side matrix B.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgesv (integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGESV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as
!&gt;    A = P * L * U,
!&gt; where P is a permutation matrix, L is unit lower triangular, and U is
!&gt; upper triangular.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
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

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the N-by-N coefficient matrix A.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS matrix of right hand side matrix B.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgesv (integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGESV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N matrix and X and B are N-by-NRHS matrices.
!&gt;
!&gt; The LU decomposition with partial pivoting and row interchanges is
!&gt; used to factor A as
!&gt;    A = P * L * U,
!&gt; where P is a permutation matrix, L is unit lower triangular, and U is
!&gt; upper triangular.  The factored form of A is then used to solve the
!&gt; system of equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the N-by-N coefficient matrix A.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices that define the permutation matrix P;
!&gt;          row i of the matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS matrix of right hand side matrix B.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero.  The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, so the solution could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
