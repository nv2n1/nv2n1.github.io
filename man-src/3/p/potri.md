---
title: "potri(3)"
name: "potri"
section: "3"
letter: "p"
url: "/docs/linux/man/3-potri/"
description: "potri – potri: triangular inverse"
---

<p>potri – potri: triangular inverse</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpotri (uplo, n, a, lda, info) CPOTRI subroutine dpotri (uplo, n, a, lda, info) DPOTRI subroutine spotri (uplo, n, a, lda, info) SPOTRI subroutine zpotri (uplo, n, a, lda, info) ZPOTRI</p> <h2>Function Documentation</h2> <h3>subroutine cpotri (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CPOTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOTRI computes the inverse of a complex Hermitian positive definite
!&gt; matrix A using the Cholesky factorization A = U**H*U or A = L*L**H
!&gt; computed by CPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, as computed by
!&gt;          CPOTRF.
!&gt;          On exit, the upper or lower triangle of the (Hermitian)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpotri (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DPOTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOTRI computes the inverse of a real symmetric positive definite
!&gt; matrix A using the Cholesky factorization A = U**T*U or A = L*L**T
!&gt; computed by DPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, as computed by
!&gt;          DPOTRF.
!&gt;          On exit, the upper or lower triangle of the (symmetric)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spotri (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SPOTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOTRI computes the inverse of a real symmetric positive definite
!&gt; matrix A using the Cholesky factorization A = U**T*U or A = L*L**T
!&gt; computed by SPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T, as computed by
!&gt;          SPOTRF.
!&gt;          On exit, the upper or lower triangle of the (symmetric)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpotri (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZPOTRI</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOTRI computes the inverse of a complex Hermitian positive definite
!&gt; matrix A using the Cholesky factorization A = U**H*U or A = L*L**H
!&gt; computed by ZPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the triangular factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H, as computed by
!&gt;          ZPOTRF.
!&gt;          On exit, the upper or lower triangle of the (Hermitian)
!&gt;          inverse of A, overwriting the input factor U or L.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the (i,i) element of the factor U or L is
!&gt;                zero, and the inverse could not be computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
