---
title: "trtri(3)"
name: "trtri"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trtri/"
description: "trtri – trtri: triangular inverse"
---

<p>trtri – trtri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrtri (uplo, diag, n, a, lda, info) CTRTRI subroutine dtrtri (uplo, diag, n, a, lda, info) DTRTRI subroutine strtri (uplo, diag, n, a, lda, info) STRTRI subroutine ztrtri (uplo, diag, n, a, lda, info) ZTRTRI</p> <h2>Function Documentation</h2> <h3>subroutine ctrtri (character uplo, character diag, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CTRTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRTRI computes the inverse of a complex upper or lower triangular
!&gt; matrix A.
!&gt;
!&gt; This is the Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;               matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dtrtri (character uplo, character diag, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DTRTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRTRI computes the inverse of a real upper or lower triangular
!&gt; matrix A.
!&gt;
!&gt; This is the Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;               matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine strtri (character uplo, character diag, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>STRTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRTRI computes the inverse of a real upper or lower triangular
!&gt; matrix A.
!&gt;
!&gt; This is the Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;               matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ztrtri (character uplo, character diag, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZTRTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRTRI computes the inverse of a complex upper or lower triangular
!&gt; matrix A.
!&gt;
!&gt; This is the Level 3 BLAS version of the algorithm.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;          = 'N':  A is non-unit triangular;
!&gt;          = 'U':  A is unit triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.  If DIAG = 'U', the
!&gt;          diagonal elements of A are also not referenced and are
!&gt;          assumed to be 1.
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
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0: if INFO = i, A(i,i) is exactly zero.  The triangular
!&gt;               matrix is singular and its inverse can not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
