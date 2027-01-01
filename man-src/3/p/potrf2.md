---
title: "potrf2(3)"
name: "potrf2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-potrf2/"
description: "potrf2 – potrf2: triangular factor panel, recursive?"
---

<p>potrf2 – potrf2: triangular factor panel, recursive?</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>recursive subroutine cpotrf2 (uplo, n, a, lda, info) CPOTRF2 recursive subroutine dpotrf2 (uplo, n, a, lda, info) DPOTRF2 recursive subroutine spotrf2 (uplo, n, a, lda, info) SPOTRF2 recursive subroutine zpotrf2 (uplo, n, a, lda, info) ZPOTRF2</p> <h2>Function Documentation</h2> <h3>recursive subroutine cpotrf2 (character uplo, integer n, complex, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>CPOTRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOTRF2 computes the Cholesky factorization of a Hermitian
!&gt; positive definite matrix A using the recursive algorithm.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = n/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt; The subroutine calls itself to factor A11. Update and scale A21
!&gt; or A12, update A22 then calls itself to factor A22.
!&gt;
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

<p>NAG Ltd.</p> <h3>recursive subroutine dpotrf2 (character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>DPOTRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOTRF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A using the recursive algorithm.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = n/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt; The subroutine calls itself to factor A11. Update and scale A21
!&gt; or A12, update A22 then calls itself to factor A22.
!&gt;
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

<p>NAG Ltd.</p> <h3>recursive subroutine spotrf2 (character uplo, integer n, real, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>SPOTRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOTRF2 computes the Cholesky factorization of a real symmetric
!&gt; positive definite matrix A using the recursive algorithm.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**T * U,  if UPLO = 'U', or
!&gt;    A = L  * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = n/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt; The subroutine calls itself to factor A11. Update and scale A21
!&gt; or A12, update A22 then call itself to factor A22.
!&gt;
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

<p>NAG Ltd.</p> <h3>recursive subroutine zpotrf2 (character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, integer info)</h3>
<p><b>ZPOTRF2</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOTRF2 computes the Cholesky factorization of a Hermitian
!&gt; positive definite matrix A using the recursive algorithm.
!&gt;
!&gt; The factorization has the form
!&gt;    A = U**H * U,  if UPLO = 'U', or
!&gt;    A = L  * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is lower triangular.
!&gt;
!&gt; This is the recursive version of the algorithm. It divides
!&gt; the matrix into four submatrices:
!&gt;
!&gt;        [  A11 | A12  ]  where A11 is n1 by n1 and A22 is n2 by n2
!&gt;    A = [ -----|----- ]  with n1 = n/2
!&gt;        [  A21 | A22  ]       n2 = n-n1
!&gt;
!&gt; The subroutine calls itself to factor A11. Update and scale A21
!&gt; or A12, update A22 then call itself to factor A22.
!&gt;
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

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
