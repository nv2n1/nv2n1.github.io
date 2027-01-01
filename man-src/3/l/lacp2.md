---
title: "lacp2(3)"
name: "lacp2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacp2/"
description: "lacp2 – lacp2: general matrix, convert real to complex"
---

<p>lacp2 – lacp2: general matrix, convert real to complex</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacp2 (uplo, m, n, a, lda, b, ldb) CLACP2 copies all or part of a real two-dimensional array to a complex array. subroutine zlacp2 (uplo, m, n, a, lda, b, ldb) ZLACP2 copies all or part of a real two-dimensional array to a complex array.</p> <h2>Function Documentation</h2> <h3>subroutine clacp2 (character uplo, integer m, integer n, real, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>CLACP2</b> copies all or part of a real two-dimensional array to a complex array.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACP2 copies all or part of a real two-dimensional matrix A to a
!&gt; complex matrix B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be copied to B.
!&gt;          = 'U':      Upper triangular part
!&gt;          = 'L':      Lower triangular part
!&gt;          Otherwise:  All of the matrix A
!&gt; </pre>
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
!&gt;          The m by n matrix A.  If UPLO = 'U', only the upper trapezium
!&gt;          is accessed; if UPLO = 'L', only the lower trapezium is
!&gt;          accessed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          On exit, B = A in the locations specified by UPLO.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlacp2 (character uplo, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>ZLACP2</b> copies all or part of a real two-dimensional array to a complex array.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACP2 copies all or part of a real two-dimensional matrix A to a
!&gt; complex matrix B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies the part of the matrix A to be copied to B.
!&gt;          = 'U':      Upper triangular part
!&gt;          = 'L':      Lower triangular part
!&gt;          Otherwise:  All of the matrix A
!&gt; </pre>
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
!&gt;          The m by n matrix A.  If UPLO = 'U', only the upper trapezium
!&gt;          is accessed; if UPLO = 'L', only the lower trapezium is
!&gt;          accessed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          On exit, B = A in the locations specified by UPLO.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
