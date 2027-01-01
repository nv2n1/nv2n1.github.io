---
title: "potrf(3)"
name: "potrf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-potrf/"
description: "potrf – potrf: triangular factor"
---

<p>potrf – potrf: triangular factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpotrf (uplo, n, a, lda, info) CPOTRF subroutine dpotrf (uplo, n, a, lda, info) DPOTRF subroutine spotrf (uplo, n, a, lda, info) SPOTRF subroutine zpotrf (uplo, n, a, lda, info) ZPOTRF</p> <h2>Function Documentation</h2> <h3>subroutine cpotrf (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CPOTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOTRF computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the block version of the algorithm, calling Level 3 BLAS.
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H*U or A = L*L**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dpotrf (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DPOTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOTRF computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the block version of the algorithm, calling Level 3 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine spotrf (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SPOTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOTRF computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the block version of the algorithm, calling Level 3 BLAS.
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
!&gt;          On entry, the symmetric matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**T*U or A = L*L**T.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zpotrf (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZPOTRF</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOTRF computes the Cholesky factorization of a complex Hermitian
!&gt; positive definite matrix A.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the block version of the algorithm, calling Level 3 BLAS.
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
!&gt;          On entry, the Hermitian matrix A.  If UPLO = 'U', the leading
!&gt;          N-by-N upper triangular part of A contains the upper
!&gt;          triangular part of the matrix A, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of A contains the lower
!&gt;          triangular part of the matrix A, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt;
!&gt;          On exit, if INFO = 0, the factor U or L from the Cholesky
!&gt;          factorization A = U**H *U or A = L*L**H.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                is not positive, and the factorization could not be
!&gt;                completed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
