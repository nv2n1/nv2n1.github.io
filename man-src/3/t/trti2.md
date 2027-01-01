---
title: "trti2(3)"
name: "trti2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trti2/"
description: "trti2 – trti2: triangular inverse, level 2"
---

<p>trti2 – trti2: triangular inverse, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrti2 (uplo, diag, n, a, lda, info) CTRTI2 computes the inverse of a triangular matrix (unblocked algorithm). subroutine dtrti2 (uplo, diag, n, a, lda, info) DTRTI2 computes the inverse of a triangular matrix (unblocked algorithm). subroutine strti2 (uplo, diag, n, a, lda, info) STRTI2 computes the inverse of a triangular matrix (unblocked algorithm). subroutine ztrti2 (uplo, diag, n, a, lda, info) ZTRTI2 computes the inverse of a triangular matrix (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine ctrti2 (character uplo, character diag, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CTRTI2</b> computes the inverse of a triangular matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRTI2 computes the inverse of a complex upper or lower triangular
!&gt; matrix.
!&gt;
!&gt; This is the Level 2 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading n by n upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
!&gt;
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same storage format.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtrti2 (character uplo, character diag, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DTRTI2</b> computes the inverse of a triangular matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRTI2 computes the inverse of a real upper or lower triangular
!&gt; matrix.
!&gt;
!&gt; This is the Level 2 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading n by n upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
!&gt;
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same storage format.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strti2 (character uplo, character diag, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>STRTI2</b> computes the inverse of a triangular matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRTI2 computes the inverse of a real upper or lower triangular
!&gt; matrix.
!&gt;
!&gt; This is the Level 2 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading n by n upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
!&gt;
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same storage format.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztrti2 (character uplo, character diag, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZTRTI2</b> computes the inverse of a triangular matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRTI2 computes the inverse of a complex upper or lower triangular
!&gt; matrix.
!&gt;
!&gt; This is the Level 2 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the matrix A is upper or lower triangular.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          Specifies whether or not the matrix A is unit triangular.
!&gt;          = 'N':  Non-unit triangular
!&gt;          = 'U':  Unit triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading n by n upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
!&gt;
!&gt;          On exit, the (triangular) inverse of the original matrix, in
!&gt;          the same storage format.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
