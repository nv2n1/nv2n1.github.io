---
title: "ilalr(3)"
name: "ilalr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ilalr/"
description: "ilalr – ilalr: find non-zero row"
---

<p>ilalr – ilalr: find non-zero row</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function ilaclr (m, n, a, lda) ILACLR scans a matrix for its last non-zero row. integer function iladlr (m, n, a, lda) ILADLR scans a matrix for its last non-zero row. integer function ilaslr (m, n, a, lda) ILASLR scans a matrix for its last non-zero row. integer function ilazlr (m, n, a, lda) ILAZLR scans a matrix for its last non-zero row.</p> <h2>Function Documentation</h2> <h3>integer function ilaclr (integer m, integer n, complex, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILACLR</b> scans a matrix for its last non-zero row.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILACLR scans A for its last non-zero row.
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

<p>NAG Ltd.</p> <h3>integer function iladlr (integer m, integer n, double precision, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILADLR</b> scans a matrix for its last non-zero row.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILADLR scans A for its last non-zero row.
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

<p>NAG Ltd.</p> <h3>integer function ilaslr (integer m, integer n, real, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILASLR</b> scans a matrix for its last non-zero row.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILASLR scans A for its last non-zero row.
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

<p>NAG Ltd.</p> <h3>integer function ilazlr (integer m, integer n, complex*16, dimension( lda, * ) a, integer lda)</h3>
<p><b>ILAZLR</b> scans a matrix for its last non-zero row.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ILAZLR scans A for its last non-zero row.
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
