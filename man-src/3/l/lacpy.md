---
title: "lacpy(3)"
name: "lacpy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lacpy/"
description: "lacpy – lacpy: copy matrix"
---

<p>lacpy – lacpy: copy matrix</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clacpy (uplo, m, n, a, lda, b, ldb) CLACPY copies all or part of one two-dimensional array to another. subroutine dlacpy (uplo, m, n, a, lda, b, ldb) DLACPY copies all or part of one two-dimensional array to another. subroutine slacpy (uplo, m, n, a, lda, b, ldb) SLACPY copies all or part of one two-dimensional array to another. subroutine zlacpy (uplo, m, n, a, lda, b, ldb) ZLACPY copies all or part of one two-dimensional array to another.</p> <h2>Function Documentation</h2> <h3>subroutine clacpy (character uplo, integer m, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>CLACPY</b> copies all or part of one two-dimensional array to another.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLACPY copies all or part of a two-dimensional matrix A to another
!&gt; matrix B.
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

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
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

<p>NAG Ltd.</p> <h3>subroutine dlacpy (character uplo, integer m, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>DLACPY</b> copies all or part of one two-dimensional array to another.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLACPY copies all or part of a two-dimensional matrix A to another
!&gt; matrix B.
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
!&gt;          The m by n matrix A.  If UPLO = 'U', only the upper triangle
!&gt;          or trapezoid is accessed; if UPLO = 'L', only the lower
!&gt;          triangle or trapezoid is accessed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          On exit, B = A in the locations specified by UPLO.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slacpy (character uplo, integer m, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>SLACPY</b> copies all or part of one two-dimensional array to another.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLACPY copies all or part of a two-dimensional matrix A to another
!&gt; matrix B.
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
!&gt;          The m by n matrix A.  If UPLO = 'U', only the upper triangle
!&gt;          or trapezoid is accessed; if UPLO = 'L', only the lower
!&gt;          triangle or trapezoid is accessed.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          On exit, B = A in the locations specified by UPLO.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlacpy (character uplo, integer m, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb)</h3>
<p><b>ZLACPY</b> copies all or part of one two-dimensional array to another.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLACPY copies all or part of a two-dimensional matrix A to another
!&gt; matrix B.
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

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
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
