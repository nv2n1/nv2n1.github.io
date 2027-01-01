---
title: "hegs2(3)"
name: "hegs2"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hegs2/"
description: "hegs2 – {he,sy}gs2: reduction to standard form, level 2"
---

<p>hegs2 – {he,sy}gs2: reduction to standard form, level 2</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chegs2 (itype, uplo, n, a, lda, b, ldb, info) CHEGS2 reduces a Hermitian definite generalized eigenproblem to standard form, using the factorization results obtained from cpotrf (unblocked algorithm). subroutine dsygs2 (itype, uplo, n, a, lda, b, ldb, info) DSYGS2 reduces a symmetric definite generalized eigenproblem to standard form, using the factorization results obtained from spotrf (unblocked algorithm). subroutine ssygs2 (itype, uplo, n, a, lda, b, ldb, info) SSYGS2 reduces a symmetric definite generalized eigenproblem to standard form, using the factorization results obtained from spotrf (unblocked algorithm). subroutine zhegs2 (itype, uplo, n, a, lda, b, ldb, info) ZHEGS2 reduces a Hermitian definite generalized eigenproblem to standard form, using the factorization results obtained from cpotrf (unblocked algorithm).</p> <h2>Function Documentation</h2> <h3>subroutine chegs2 (integer itype, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CHEGS2</b> reduces a Hermitian definite generalized eigenproblem to standard form, using the factorization results obtained from cpotrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEGS2 reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H *A*L.
!&gt;
!&gt; B must have been previously factorized as U**H *U or L*L**H by ZPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H *A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored, and how B has been factorized.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          as returned by CPOTRF.
!&gt;          B is modified by the routine but restored on exit.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsygs2 (integer itype, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DSYGS2</b> reduces a symmetric definite generalized eigenproblem to standard form, using the factorization results obtained from spotrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYGS2 reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T *A*L.
!&gt;
!&gt; B must have been previously factorized as U**T *U or L*L**T by DPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T *A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored, and how B has been factorized.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          as returned by DPOTRF.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssygs2 (integer itype, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SSYGS2</b> reduces a symmetric definite generalized eigenproblem to standard form, using the factorization results obtained from spotrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYGS2 reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T *A*L.
!&gt;
!&gt; B must have been previously factorized as U**T *U or L*L**T by SPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T *A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          symmetric matrix A is stored, and how B has been factorized.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          as returned by SPOTRF.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhegs2 (integer itype, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZHEGS2</b> reduces a Hermitian definite generalized eigenproblem to standard form, using the factorization results obtained from cpotrf (unblocked algorithm).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEGS2 reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H *A*L.
!&gt;
!&gt; B must have been previously factorized as U**H *U or L*L**H by ZPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H *A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          Specifies whether the upper or lower triangular part of the
!&gt;          Hermitian matrix A is stored, and how B has been factorized.
!&gt;          = 'U':  Upper triangular
!&gt;          = 'L':  Lower triangular
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          On exit, if INFO = 0, the transformed matrix, stored in the
!&gt;          same format as A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          The triangular factor from the Cholesky factorization of B,
!&gt;          as returned by ZPOTRF.
!&gt;          B is modified by the routine but restored on exit.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
