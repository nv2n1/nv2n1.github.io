---
title: "getf2(3)"
name: "getf2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getf2/"
description: "getf2 – getf2: triangular factor panel, level 2"
---

<p>getf2 – getf2: triangular factor panel, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetf2 (m, n, a, lda, ipiv, info) CGETF2 computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm). subroutine dgetf2 (m, n, a, lda, ipiv, info) DGETF2 computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm). subroutine sgetf2 (m, n, a, lda, ipiv, info) SGETF2 computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm). subroutine zgetf2 (m, n, a, lda, ipiv, info) ZGETF2 computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine cgetf2 (integer m, integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>CGETF2</b> computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETF2 computes an LU factorization of a general m-by-n matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 2 BLAS version of the algorithm.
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
!&gt;          On entry, the m by n matrix to be factored.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgetf2 (integer m, integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>DGETF2</b> computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETF2 computes an LU factorization of a general m-by-n matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 2 BLAS version of the algorithm.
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
!&gt;          On entry, the m by n matrix to be factored.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgetf2 (integer m, integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>SGETF2</b> computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETF2 computes an LU factorization of a general m-by-n matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 2 BLAS version of the algorithm.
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
!&gt;          On entry, the m by n matrix to be factored.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgetf2 (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, integer info)</h3>
<p><b>ZGETF2</b> computes the LU factorization of a general m-by-n matrix using partial pivoting with row interchanges (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETF2 computes an LU factorization of a general m-by-n matrix A
!&gt; using partial pivoting with row interchanges.
!&gt;
!&gt; The factorization has the form
!&gt;    A = P * L * U
!&gt; where P is a permutation matrix, L is lower triangular with unit
!&gt; diagonal elements (lower trapezoidal if m &gt; n), and U is upper
!&gt; triangular (upper trapezoidal if m &lt; n).
!&gt;
!&gt; This is the right-looking Level 2 BLAS version of the algorithm.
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
!&gt;          On entry, the m by n matrix to be factored.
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
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, U(k,k) is exactly zero. The factorization
!&gt;               has been completed, but the factor U is exactly
!&gt;               singular, and division by zero will occur if it is used
!&gt;               to solve a system of equations.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
