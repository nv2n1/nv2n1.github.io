---
title: "getri(3)"
name: "getri"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getri/"
description: "getri – getri: triangular inverse"
---

<p>getri – getri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgetri (n, a, lda, ipiv, work, lwork, info) CGETRI subroutine dgetri (n, a, lda, ipiv, work, lwork, info) DGETRI subroutine sgetri (n, a, lda, ipiv, work, lwork, info) SGETRI subroutine zgetri (n, a, lda, ipiv, work, lwork, info) ZGETRI</p> <h2>Function Documentation</h2> <h3>subroutine cgetri (integer n, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CGETRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGETRI computes the inverse of a matrix using the LU factorization
!&gt; computed by CGETRF.
!&gt;
!&gt; This method inverts U and then computes inv(A) by solving the system
!&gt; inv(A)*L = inv(U) for inv(A).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the factors L and U from the factorization
!&gt;          A = P*L*U as computed by CGETRF.
!&gt;          On exit, if INFO = 0, the inverse of the original matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices from CGETRF; for 1&lt;=i&lt;=N, row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, then WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For optimal performance LWORK &gt;= N*NB, where NB is
!&gt;          the optimal blocksize returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero; the matrix is
!&gt;                singular and its inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgetri (integer n, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DGETRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGETRI computes the inverse of a matrix using the LU factorization
!&gt; computed by DGETRF.
!&gt;
!&gt; This method inverts U and then computes inv(A) by solving the system
!&gt; inv(A)*L = inv(U) for inv(A).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the factors L and U from the factorization
!&gt;          A = P*L*U as computed by DGETRF.
!&gt;          On exit, if INFO = 0, the inverse of the original matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices from DGETRF; for 1&lt;=i&lt;=N, row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, then WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For optimal performance LWORK &gt;= N*NB, where NB is
!&gt;          the optimal blocksize returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero; the matrix is
!&gt;                singular and its inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgetri (integer n, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SGETRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGETRI computes the inverse of a matrix using the LU factorization
!&gt; computed by SGETRF.
!&gt;
!&gt; This method inverts U and then computes inv(A) by solving the system
!&gt; inv(A)*L = inv(U) for inv(A).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the factors L and U from the factorization
!&gt;          A = P*L*U as computed by SGETRF.
!&gt;          On exit, if INFO = 0, the inverse of the original matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices from SGETRF; for 1&lt;=i&lt;=N, row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, then WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For optimal performance LWORK &gt;= N*NB, where NB is
!&gt;          the optimal blocksize returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero; the matrix is
!&gt;                singular and its inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgetri (integer n, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZGETRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGETRI computes the inverse of a matrix using the LU factorization
!&gt; computed by ZGETRF.
!&gt;
!&gt; This method inverts U and then computes inv(A) by solving the system
!&gt; inv(A)*L = inv(U) for inv(A).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the factors L and U from the factorization
!&gt;          A = P*L*U as computed by ZGETRF.
!&gt;          On exit, if INFO = 0, the inverse of the original matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          The pivot indices from ZGETRF; for 1&lt;=i&lt;=N, row i of the
!&gt;          matrix was interchanged with row IPIV(i).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO=0, then WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= max(1,N).
!&gt;          For optimal performance LWORK &gt;= N*NB, where NB is
!&gt;          the optimal blocksize returned by ILAENV.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, U(i,i) is exactly zero; the matrix is
!&gt;                singular and its inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
