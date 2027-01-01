---
title: "potf2(3)"
name: "potf2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-potf2/"
description: "potf2 – potf2: triangular factor panel, level 2"
---

<p>potf2 – potf2: triangular factor panel, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpotf2 (uplo, n, a, lda, info) CPOTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm). subroutine dpotf2 (uplo, n, a, lda, info) DPOTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm). subroutine spotf2 (uplo, n, a, lda, info) SPOTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm). subroutine zpotf2 (uplo, n, a, lda, info) ZPOTF2 computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine cpotf2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CPOTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOTF2 computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H *U  or A = L*L**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpotf2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DPOTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOTF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T *U  or A = L*L**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spotf2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SPOTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOTF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T *U  or A = L*L**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpotf2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZPOTF2</b> computes the Cholesky factorization of a symmetric/Hermitian positive definite matrix (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOTF2 computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U ,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the unblocked version of the algorithm, calling Level 2 BLAS.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          n by n upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading n by n lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H *U  or A = L*L**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -k, the k-th argument had an illegal value
!&gt;          &gt; 0: if INFO = k, the leading principal minor of order k
!&gt;               is not positive, and the factorization could not be
!&gt;               completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
