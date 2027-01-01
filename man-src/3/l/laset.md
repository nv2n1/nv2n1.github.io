---
title: "laset(3)"
name: "laset"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laset/"
description: "laset – laset: set matrix"
---

<p>laset – laset: set matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine claset (uplo, m, n, alpha, beta, a, lda) CLASET initializes the off-diagonal elements and the diagonal elements of a matrix to given values. subroutine dlaset (uplo, m, n, alpha, beta, a, lda) DLASET initializes the off-diagonal elements and the diagonal elements of a matrix to given values. subroutine slaset (uplo, m, n, alpha, beta, a, lda) SLASET initializes the off-diagonal elements and the diagonal elements of a matrix to given values. subroutine zlaset (uplo, m, n, alpha, beta, a, lda) ZLASET initializes the off-diagonal elements and the diagonal elements of a matrix to given values.</p> <h2>Function Documentation</h2> <h3>subroutine claset (character uplo, integer m, integer n, complex alpha, complex beta, complex, dimension( lda, * ) a, integer lda)</h3>
<p><b>CLASET</b> initializes the off-diagonal elements and the diagonal elements of a matrix to given values.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLASET initializes a 2-D array A to BETA on the diagonal and
!&gt; ALPHA on the offdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be set.
!&gt;          = 'U':      Upper triangular part is set. The lower triangle
!&gt;                      is unchanged.
!&gt;          = 'L':      Lower triangular part is set. The upper triangle
!&gt;                      is unchanged.
!&gt;          Otherwise:  All of the matrix A is set.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the number of rows of A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the number of columns of A.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;          All the offdiagonal array elements are set to ALPHA.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX
!&gt;          All the diagonal array elements are set to BETA.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, A(i,j) = ALPHA, 1 &lt;= i &lt;= m, 1 &lt;= j &lt;= n, i.ne.j;
!&gt;                   A(i,i) = BETA , 1 &lt;= i &lt;= min(m,n)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlaset (character uplo, integer m, integer n, double precision alpha, double precision beta, double precision, dimension( lda, * ) a, integer lda)</h3>
<p><b>DLASET</b> initializes the off-diagonal elements and the diagonal elements of a matrix to given values.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLASET initializes an m-by-n matrix A to BETA on the diagonal and
!&gt; ALPHA on the offdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be set.
!&gt;          = 'U':      Upper triangular part is set; the strictly lower
!&gt;                      triangular part of A is not changed.
!&gt;          = 'L':      Lower triangular part is set; the strictly upper
!&gt;                      triangular part of A is not changed.
!&gt;          Otherwise:  All of the matrix A is set.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;          The constant to which the offdiagonal elements are to be set.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is DOUBLE PRECISION
!&gt;          The constant to which the diagonal elements are to be set.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On exit, the leading m-by-n submatrix of A is set as follows:
!&gt;
!&gt;          if UPLO = 'U', A(i,j) = ALPHA, 1&lt;=i&lt;=j-1, 1&lt;=j&lt;=n,
!&gt;          if UPLO = 'L', A(i,j) = ALPHA, j+1&lt;=i&lt;=m, 1&lt;=j&lt;=n,
!&gt;          otherwise,     A(i,j) = ALPHA, 1&lt;=i&lt;=m, 1&lt;=j&lt;=n, i.ne.j,
!&gt;
!&gt;          and, for all UPLO, A(i,i) = BETA, 1&lt;=i&lt;=min(m,n).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaset (character uplo, integer m, integer n, real alpha, real beta, real, dimension( lda, * ) a, integer lda)</h3>
<p><b>SLASET</b> initializes the off-diagonal elements and the diagonal elements of a matrix to given values.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLASET initializes an m-by-n matrix A to BETA on the diagonal and
!&gt; ALPHA on the offdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be set.
!&gt;          = 'U':      Upper triangular part is set; the strictly lower
!&gt;                      triangular part of A is not changed.
!&gt;          = 'L':      Lower triangular part is set; the strictly upper
!&gt;                      triangular part of A is not changed.
!&gt;          Otherwise:  All of the matrix A is set.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;          The constant to which the offdiagonal elements are to be set.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is REAL
!&gt;          The constant to which the diagonal elements are to be set.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On exit, the leading m-by-n submatrix of A is set as follows:
!&gt;
!&gt;          if UPLO = 'U', A(i,j) = ALPHA, 1&lt;=i&lt;=j-1, 1&lt;=j&lt;=n,
!&gt;          if UPLO = 'L', A(i,j) = ALPHA, j+1&lt;=i&lt;=m, 1&lt;=j&lt;=n,
!&gt;          otherwise,     A(i,j) = ALPHA, 1&lt;=i&lt;=m, 1&lt;=j&lt;=n, i.ne.j,
!&gt;
!&gt;          and, for all UPLO, A(i,i) = BETA, 1&lt;=i&lt;=min(m,n).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlaset (character uplo, integer m, integer n, complex*16 alpha, complex*16 beta, complex*16, dimension( lda, * ) a, integer lda)</h3>
<p><b>ZLASET</b> initializes the off-diagonal elements and the diagonal elements of a matrix to given values.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLASET initializes a 2-D array A to BETA on the diagonal and
!&gt; ALPHA on the offdiagonals.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be set.
!&gt;          = 'U':      Upper triangular part is set. The lower triangle
!&gt;                      is unchanged.
!&gt;          = 'L':      Lower triangular part is set. The upper triangle
!&gt;                      is unchanged.
!&gt;          Otherwise:  All of the matrix A is set.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          On entry, M specifies the number of rows of A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          On entry, N specifies the number of columns of A.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;          All the offdiagonal array elements are set to ALPHA.
!&gt; </pre>
<p><i>BETA</i></p>

<pre>!&gt;          BETA is COMPLEX*16
!&gt;          All the diagonal array elements are set to BETA.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the m by n matrix A.
!&gt;          On exit, A(i,j) = ALPHA, 1 &lt;= i &lt;= m, 1 &lt;= j &lt;= n, i.ne.j;
!&gt;                   A(i,i) = BETA , 1 &lt;= i &lt;= min(m,n)
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
