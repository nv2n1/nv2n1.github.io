---
title: "getrf(3)"
name: "getrf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrf/"
description: "getrf – getrf: triangular factor"
---

<p>getrf – getrf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetrf (m, n, a, lda, ipiv, info) CGETRF subroutine dgetrf (m, n, a, lda, ipiv, info) DGETRF subroutine sgetrf (m, n, a, lda, ipiv, info) SGETRF subroutine zgetrf (m, n, a, lda, ipiv, info) ZGETRF</p> <h2>Function Documentation</h2> <h3>subroutine cgetrf (integer m, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CGETRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETRF computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgetrf (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DGETRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETRF computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgetrf (integer m, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SGETRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETRF computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgetrf (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZGETRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETRF computes an LU factorization of a general M-by-N matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the M-by-N matrix to be factored.
!&gt;          On exit, the factors L and U from the factorization
!&gt;          A = P*L*U; the unit diagonal elements of L are not stored.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (min(M,N))
!&gt;          The pivot indices; for 1 &lt;= i &lt;= min(M,N), row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero. The factorization
!&gt;                has been completed, but the factor U is exactly
!&gt;                singular, and division by zero will occur if it is used
!&gt;                to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
