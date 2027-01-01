---
title: "hegst(3)"
name: "hegst"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hegst/"
description: "hegst – {he,sy}gst: reduction to standard form"
---

<p>hegst – {he,sy}gst: reduction to standard form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chegst (itype, uplo, n, a, lda, b, ldb, info) CHEGST subroutine dsygst (itype, uplo, n, a, lda, b, ldb, info) DSYGST subroutine ssygst (itype, uplo, n, a, lda, b, ldb, info) SSYGST subroutine zhegst (itype, uplo, n, a, lda, b, ldb, info) ZHEGST</p> <h2>Function Documentation</h2> <h3>subroutine chegst (integer itype, character uplo, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CHEGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHEGST reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H*A*L.
!&gt;
!&gt; B must have been previously factorized as U**H*U or L*L**H by CPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**H*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dsygst (integer itype, character uplo, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DSYGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSYGST reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T*A*L.
!&gt;
!&gt; B must have been previously factorized as U**T*U or L*L**T by DPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**T*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine ssygst (integer itype, character uplo, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SSYGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSYGST reduces a real symmetric-definite generalized eigenproblem
!&gt; to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**T or L**T*A*L.
!&gt;
!&gt; B must have been previously factorized as U**T*U or L*L**T by SPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**T)*A*inv(U) or inv(L)*A*inv(L**T);
!&gt;          = 2 or 3: compute U*A*U**T or L**T*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**T*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**T.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zhegst (integer itype, character uplo, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZHEGST</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHEGST reduces a complex Hermitian-definite generalized
!&gt; eigenproblem to standard form.
!&gt;
!&gt; If ITYPE = 1, the problem is A*x = lambda*B*x,
!&gt; and A is overwritten by inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H)
!&gt;
!&gt; If ITYPE = 2 or 3, the problem is A*B*x = lambda*x or
!&gt; B*A*x = lambda*x, and A is overwritten by U*A*U**H or L**H*A*L.
!&gt;
!&gt; B must have been previously factorized as U**H*U or L*L**H by ZPOTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ITYPE</i></p>
<pre>!&gt;          ITYPE is INTEGER
!&gt;          = 1: compute inv(U**H)*A*inv(U) or inv(L)*A*inv(L**H);
!&gt;          = 2 or 3: compute U*A*U**H or L**H*A*L.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored and B is factored as
!&gt;                  U**H*U;
!&gt;          = 'L':  Lower triangle of A is stored and B is factored as
!&gt;                  L*L**H.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices A and B.  N &gt;= 0.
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
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
