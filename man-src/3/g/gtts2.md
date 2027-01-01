---
title: "gtts2(3)"
name: "gtts2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gtts2/"
description: "gtts2 – gtts2: triangular solve using factor"
---

<p>gtts2 – gtts2: triangular solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgtts2 (itrans, n, nrhs, dl, d, du, du2, ipiv, b, ldb) CGTTS2 solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf. subroutine dgtts2 (itrans, n, nrhs, dl, d, du, du2, ipiv, b, ldb) DGTTS2 solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf. subroutine sgtts2 (itrans, n, nrhs, dl, d, du, du2, ipiv, b, ldb) SGTTS2 solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf. subroutine zgtts2 (itrans, n, nrhs, dl, d, du, du2, ipiv, b, ldb) ZGTTS2 solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf.</p> <h2>Function Documentation</h2> <h3>subroutine cgtts2 (integer itrans, integer n, integer nrhs, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( * ) du2, integer, dimension( * ) ipiv, complex, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>CGTTS2</b> solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGTTS2 solves one of the systems of equations
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt; with a tridiagonal matrix A using the LU factorization computed
!&gt; by CGTTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITRANS</i></p>
<pre>!&gt;          ITRANS is INTEGER
!&gt;          Specifies the form of the system of equations.
!&gt;          = 0:  A * X = B     (No transpose)
!&gt;          = 1:  A**T * X = B  (Transpose)
!&gt;          = 2:  A**H * X = B  (Conjugate transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          The (n-1) elements of the first super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX array, dimension (N-2)
!&gt;          The (n-2) elements of the second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix of right hand side vectors B.
!&gt;          On exit, B is overwritten by the solution vectors X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgtts2 (integer itrans, integer n, integer nrhs, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( * ) du2, integer, dimension( * ) ipiv, double precision, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>DGTTS2</b> solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGTTS2 solves one of the systems of equations
!&gt;    A*X = B  or  A**T*X = B,
!&gt; with a tridiagonal matrix A using the LU factorization computed
!&gt; by DGTTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITRANS</i></p>
<pre>!&gt;          ITRANS is INTEGER
!&gt;          Specifies the form of the system of equations.
!&gt;          = 0:  A * X = B  (No transpose)
!&gt;          = 1:  A**T* X = B  (Transpose)
!&gt;          = 2:  A**T* X = B  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          The (n-1) elements of the first super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is DOUBLE PRECISION array, dimension (N-2)
!&gt;          The (n-2) elements of the second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix of right hand side vectors B.
!&gt;          On exit, B is overwritten by the solution vectors X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgtts2 (integer itrans, integer n, integer nrhs, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( * ) du2, integer, dimension( * ) ipiv, real, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>SGTTS2</b> solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGTTS2 solves one of the systems of equations
!&gt;    A*X = B  or  A**T*X = B,
!&gt; with a tridiagonal matrix A using the LU factorization computed
!&gt; by SGTTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITRANS</i></p>
<pre>!&gt;          ITRANS is INTEGER
!&gt;          Specifies the form of the system of equations.
!&gt;          = 0:  A * X = B  (No transpose)
!&gt;          = 1:  A**T* X = B  (Transpose)
!&gt;          = 2:  A**T* X = B  (Conjugate transpose = Transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          The (n-1) elements of the first super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is REAL array, dimension (N-2)
!&gt;          The (n-2) elements of the second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix of right hand side vectors B.
!&gt;          On exit, B is overwritten by the solution vectors X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgtts2 (integer itrans, integer n, integer nrhs, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( * ) du2, integer, dimension( * ) ipiv, complex*16, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>ZGTTS2</b> solves a system of linear equations with a tridiagonal matrix using the LU factorization computed by sgttrf.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGTTS2 solves one of the systems of equations
!&gt;    A * X = B,  A**T * X = B,  or  A**H * X = B,
!&gt; with a tridiagonal matrix A using the LU factorization computed
!&gt; by ZGTTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITRANS</i></p>
<pre>!&gt;          ITRANS is INTEGER
!&gt;          Specifies the form of the system of equations.
!&gt;          = 0:  A * X = B     (No transpose)
!&gt;          = 1:  A**T * X = B  (Transpose)
!&gt;          = 2:  A**H * X = B  (Conjugate transpose)
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) multipliers that define the matrix L from the
!&gt;          LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          The n diagonal elements of the upper triangular matrix U from
!&gt;          the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          The (n-1) elements of the first super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX*16 array, dimension (N-2)
!&gt;          The (n-2) elements of the second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the matrix of right hand side vectors B.
!&gt;          On exit, B is overwritten by the solution vectors X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
