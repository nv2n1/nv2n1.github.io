---
title: "ilalc(3)"
name: "ilalc"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilalc/"
description: "ilalc – ilalc: find non-zero col"
---

<p>ilalc – ilalc: find non-zero col</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilaclc (m, n, a, lda) ILACLC scans a matrix for its last non-zero column. integer function iladlc (m, n, a, lda) ILADLC scans a matrix for its last non-zero column. integer function ilaslc (m, n, a, lda) ILASLC scans a matrix for its last non-zero column. integer function ilazlc (m, n, a, lda) ILAZLC scans a matrix for its last non-zero column.</p> <h2>Function Documentation</h2> <h3>integer function ilaclc (integer m, integer n, complex, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILACLC</b> scans a matrix for its last non-zero column.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILACLC scans A for its last non-zero column.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>integer function iladlc (integer m, integer n, double precision, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILADLC</b> scans a matrix for its last non-zero column.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILADLC scans A for its last non-zero column.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>integer function ilaslc (integer m, integer n, real, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILASLC</b> scans a matrix for its last non-zero column.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILASLC scans A for its last non-zero column.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>integer function ilazlc (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILAZLC</b> scans a matrix for its last non-zero column.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILAZLC scans A for its last non-zero column.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The m by n matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
