---
title: "gtsv(3)"
name: "gtsv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtsv/"
description: "gtsv – gtsv: factor and solve"
---

<p>gtsv – gtsv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgtsv (n, nrhs, dl, d, du, b, ldb, info) CGTSV computes the solution to system of linear equations A * X = B for GT matrices subroutine dgtsv (n, nrhs, dl, d, du, b, ldb, info) DGTSV computes the solution to system of linear equations A * X = B for GT matrices subroutine sgtsv (n, nrhs, dl, d, du, b, ldb, info) SGTSV computes the solution to system of linear equations A * X = B for GT matrices subroutine zgtsv (n, nrhs, dl, d, du, b, ldb, info) ZGTSV computes the solution to system of linear equations A * X = B for GT matrices</p> <h2>Function Documentation</h2> <h3>subroutine cgtsv (integer n, integer nrhs, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CGTSV computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGTSV  solves the equation
!&gt;
!&gt;    A*X = B,
!&gt;
!&gt; where A is an N-by-N tridiagonal matrix, by Gaussian elimination with
!&gt; partial pivoting.
!&gt;
!&gt; Note that the equation  A**T *X = B  may be solved by interchanging the
!&gt; order of the arguments DU and DL.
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
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) subdiagonal elements of
!&gt;          A.
!&gt;          On exit, DL is overwritten by the (n-2) elements of the
!&gt;          second superdiagonal of the upper triangular matrix U from
!&gt;          the LU factorization of A, in DL(1), ..., DL(n-2).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;          On exit, D is overwritten by the n diagonal elements of U.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) superdiagonal elements
!&gt;          of A.
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          superdiagonal of U.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero, and the solution
!&gt;                has not been computed.  The factorization has not been
!&gt;                completed unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgtsv (integer n, integer nrhs, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DGTSV computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGTSV  solves the equation
!&gt;
!&gt;    A*X = B,
!&gt;
!&gt; where A is an n by n tridiagonal matrix, by Gaussian elimination with
!&gt; partial pivoting.
!&gt;
!&gt; Note that the equation  A**T*X = B  may be solved by interchanging the
!&gt; order of the arguments DU and DL.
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
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of the upper triangular matrix U from
!&gt;          the LU factorization of A, in DL(1), ..., DL(n-2).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of U.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix of right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N by NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, U(i,i) is exactly zero, and the solution
!&gt;               has not been computed.  The factorization has not been
!&gt;               completed unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgtsv (integer n, integer nrhs, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SGTSV computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGTSV  solves the equation
!&gt;
!&gt;    A*X = B,
!&gt;
!&gt; where A is an n by n tridiagonal matrix, by Gaussian elimination with
!&gt; partial pivoting.
!&gt;
!&gt; Note that the equation  A**T*X = B  may be solved by interchanging the
!&gt; order of the arguments DU and DL.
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
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of the upper triangular matrix U from
!&gt;          the LU factorization of A, in DL(1), ..., DL(n-2).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of U.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N by NRHS matrix of right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N by NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, U(i,i) is exactly zero, and the solution
!&gt;               has not been computed.  The factorization has not been
!&gt;               completed unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgtsv (integer n, integer nrhs, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZGTSV computes the solution to system of linear equations A * X = B for GT matrices </b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGTSV  solves the equation
!&gt;
!&gt;    A*X = B,
!&gt;
!&gt; where A is an N-by-N tridiagonal matrix, by Gaussian elimination with
!&gt; partial pivoting.
!&gt;
!&gt; Note that the equation  A**T *X = B  may be solved by interchanging the
!&gt; order of the arguments DU and DL.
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
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) subdiagonal elements of
!&gt;          A.
!&gt;          On exit, DL is overwritten by the (n-2) elements of the
!&gt;          second superdiagonal of the upper triangular matrix U from
!&gt;          the LU factorization of A, in DL(1), ..., DL(n-2).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;          On exit, D is overwritten by the n diagonal elements of U.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) superdiagonal elements
!&gt;          of A.
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          superdiagonal of U.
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
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero, and the solution
!&gt;                has not been computed.  The factorization has not been
!&gt;                completed unless i = N.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
