---
title: "posv(3)"
name: "posv"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posv/"
description: "posv – posv: factor and solve"
---

<p>posv – posv: factor and solve</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cposv (uplo, n, nrhs, a, lda, b, ldb, info) CPOSV computes the solution to system of linear equations A * X = B for PO matrices subroutine dposv (uplo, n, nrhs, a, lda, b, ldb, info) DPOSV computes the solution to system of linear equations A * X = B for PO matrices subroutine sposv (uplo, n, nrhs, a, lda, b, ldb, info) SPOSV computes the solution to system of linear equations A * X = B for PO matrices subroutine zposv (uplo, n, nrhs, a, lda, b, ldb, info) ZPOSV computes the solution to system of linear equations A * X = B for PO matrices</p> <h2>Function Documentation</h2> <h3>subroutine cposv (character uplo, integer n, integer nrhs, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> CPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPOSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H* U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and  L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dposv (character uplo, integer n, integer nrhs, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> DPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPOSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T* U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sposv (character uplo, integer n, integer nrhs, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> SPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPOSV computes the solution to a real system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N symmetric positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**T* U,  if UPLO = 'U', or
!&gt;    A = L * L**T,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zposv (character uplo, integer n, integer nrhs, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b> ZPOSV computes the solution to system of linear equations A * X = B for PO matrices</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPOSV computes the solution to a complex system of linear equations
!&gt;    A * X = B,
!&gt; where A is an N-by-N Hermitian positive definite matrix and X and B
!&gt; are N-by-NRHS matrices.
!&gt;
!&gt; The Cholesky decomposition is used to factor A as
!&gt;    A = U**H* U,  if UPLO = 'U', or
!&gt;    A = L * L**H,  if UPLO = 'L',
!&gt; where U is an upper triangular matrix and  L is a lower triangular
!&gt; matrix.  The factored form of A is then used to solve the system of
!&gt; equations A * X = B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of linear equations, i.e., the order of the
!&gt;          matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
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
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the N-by-NRHS right hand side matrix B.
!&gt;          On exit, if INFO = 0, the N-by-NRHS solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt;          &gt; 0:  if INFO = i, the leading principal minor of order i
!&gt;                of A is not positive, so the factorization could not
!&gt;                be completed, and the solution has not been computed.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
