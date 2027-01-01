---
title: "gttrf(3)"
name: "gttrf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gttrf/"
description: "gttrf – gttrf: triangular factor"
---

<p>gttrf – gttrf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgttrf (n, dl, d, du, du2, ipiv, info) CGTTRF subroutine dgttrf (n, dl, d, du, du2, ipiv, info) DGTTRF subroutine sgttrf (n, dl, d, du, du2, ipiv, info) SGTTRF subroutine zgttrf (n, dl, d, du, du2, ipiv, info) ZGTTRF</p> <h2>Function Documentation</h2> <h3>subroutine cgttrf (integer n, complex, dimension( * ) dl, complex, dimension( * ) d, complex, dimension( * ) du, complex, dimension( * ) du2, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CGTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGTTRF computes an LU factorization of a complex tridiagonal matrix A
!&gt; using elimination with partial pivoting and row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = L * U
!&gt; where L is a product of permutation and unit lower bidiagonal
!&gt; matrices and U is upper triangular with nonzeros in only the main
!&gt; diagonal and first two superdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-1) multipliers that
!&gt;          define the matrix L from the LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX array, dimension (N-2)
!&gt;          On exit, DU2 is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgttrf (integer n, double precision, dimension( * ) dl, double precision, dimension( * ) d, double precision, dimension( * ) du, double precision, dimension( * ) du2, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DGTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGTTRF computes an LU factorization of a real tridiagonal matrix A
!&gt; using elimination with partial pivoting and row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = L * U
!&gt; where L is a product of permutation and unit lower bidiagonal
!&gt; matrices and U is upper triangular with nonzeros in only the main
!&gt; diagonal and first two superdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-1) multipliers that
!&gt;          define the matrix L from the LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is DOUBLE PRECISION array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is DOUBLE PRECISION array, dimension (N-2)
!&gt;          On exit, DU2 is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgttrf (integer n, real, dimension( * ) dl, real, dimension( * ) d, real, dimension( * ) du, real, dimension( * ) du2, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SGTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGTTRF computes an LU factorization of a real tridiagonal matrix A
!&gt; using elimination with partial pivoting and row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = L * U
!&gt; where L is a product of permutation and unit lower bidiagonal
!&gt; matrices and U is upper triangular with nonzeros in only the main
!&gt; diagonal and first two superdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is REAL array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-1) multipliers that
!&gt;          define the matrix L from the LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is REAL array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is REAL array, dimension (N-2)
!&gt;          On exit, DU2 is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgttrf (integer n, complex*16, dimension( * ) dl, complex*16, dimension( * ) d, complex*16, dimension( * ) du, complex*16, dimension( * ) du2, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZGTTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGTTRF computes an LU factorization of a complex tridiagonal matrix A
!&gt; using elimination with partial pivoting and row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = L * U
!&gt; where L is a product of permutation and unit lower bidiagonal
!&gt; matrices and U is upper triangular with nonzeros in only the main
!&gt; diagonal and first two superdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.
!&gt; </pre>
<p><i>DL</i></p>

<pre>!&gt;          DL is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, DL must contain the (n-1) sub-diagonal elements of
!&gt;          A.
!&gt;
!&gt;          On exit, DL is overwritten by the (n-1) multipliers that
!&gt;          define the matrix L from the LU factorization of A.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension (N)
!&gt;          On entry, D must contain the diagonal elements of A.
!&gt;
!&gt;          On exit, D is overwritten by the n diagonal elements of the
!&gt;          upper triangular matrix U from the LU factorization of A.
!&gt; </pre>
<p><i>DU</i></p>

<pre>!&gt;          DU is COMPLEX*16 array, dimension (N-1)
!&gt;          On entry, DU must contain the (n-1) super-diagonal elements
!&gt;          of A.
!&gt;
!&gt;          On exit, DU is overwritten by the (n-1) elements of the first
!&gt;          super-diagonal of U.
!&gt; </pre>
<p><i>DU2</i></p>

<pre>!&gt;          DU2 is COMPLEX*16 array, dimension (N-2)
!&gt;          On exit, DU2 is overwritten by the (n-2) elements of the
!&gt;          second super-diagonal of U.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices; for 1 &lt;= i &lt;= n, row i of the matrix was
!&gt;          interchanged with row IPIV(i).  IPIV(i) will always be either
!&gt;          i or i+1; IPIV(i) = i indicates a row interchange was not
!&gt;          required.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
