---
title: "lacrm(3)"
name: "lacrm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacrm/"
description: "lacrm – lacrm: complex * real matrix-matrix multiply"
---

<p>lacrm – lacrm: complex * real matrix-matrix multiply</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacrm (m, n, a, lda, b, ldb, c, ldc, rwork) CLACRM multiplies a complex matrix by a square real matrix. subroutine zlacrm (m, n, a, lda, b, ldb, c, ldc, rwork) ZLACRM multiplies a complex matrix by a square real matrix.</p> <h2>Function Documentation</h2> <h3>subroutine clacrm (integer m, integer n, complex, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, complex, dimension( ldc, * ) c, integer ldc, real, dimension( * ) rwork)</h3>
<p><b>CLACRM</b> multiplies a complex matrix by a square real matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACRM performs a very simple matrix-matrix multiplication:
!&gt;          C := A * B,
!&gt; where A is M by N and complex; B is N by N and real;
!&gt; C is M by N and complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A and of the matrix C.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns and rows of the matrix B and
!&gt;          the number of columns of the matrix C.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA, N)
!&gt;          On entry, A contains the M by N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;=max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB, N)
!&gt;          On entry, B contains the N by N matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;=max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX array, dimension (LDC, N)
!&gt;          On exit, C contains the M by N matrix C.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;=max(1,N).
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (2*M*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlacrm (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldc, * ) c, integer ldc, double precision, dimension( * ) rwork)</h3>
<p><b>ZLACRM</b> multiplies a complex matrix by a square real matrix.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACRM performs a very simple matrix-matrix multiplication:
!&gt;          C := A * B,
!&gt; where A is M by N and complex; B is N by N and real;
!&gt; C is M by N and complex.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A and of the matrix C.
!&gt;          M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns and rows of the matrix B and
!&gt;          the number of columns of the matrix C.
!&gt;          N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA, N)
!&gt;          On entry, A contains the M by N matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;=max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB, N)
!&gt;          On entry, B contains the N by N matrix B.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;=max(1,N).
!&gt; </pre>
<p><i>C</i></p>

<pre>!&gt;          C is COMPLEX*16 array, dimension (LDC, N)
!&gt;          On exit, C contains the M by N matrix C.
!&gt; </pre>
<p><i>LDC</i></p>

<pre>!&gt;          LDC is INTEGER
!&gt;          The leading dimension of the array C. LDC &gt;=max(1,N).
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (2*M*N)
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
